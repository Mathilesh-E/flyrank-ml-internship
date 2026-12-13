"""Shared, leakage-aware FlyRank Lane 2 analysis pipeline."""
from pathlib import Path
from getpass import getpass
import os, json
import duckdb
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, GroupShuffleSplit
from sklearn.metrics import average_precision_score, roc_auc_score

FEATURES = ["gsc_impressions_pre15","gsc_clicks_pre15","gsc_avg_position_pre15","gsc_ctr_pre15","observed_days_pre15"]
FORBIDDEN = {"is_declining_proxy","impressions_second_half","observed_days_second_half","client_hash_id","content_hash_id","trend_direction","trend_pct","health_score","quick_win_flag"}
DATA = "hf://datasets/FlyRank/internship-warehouse/fact_content_daily_performance/month=2026-03/*.parquet"

def root():
    p=Path.cwd()
    if (p/"work").exists() and (p/"docs").exists(): return p
    p=Path("/content/flyrank-ml-internship")
    if (p/"work").exists(): return p
    raise RuntimeError("Project root missing. Open this notebook from the main GitHub branch in Colab.")

def outdir():
    p=root()/"work"/"outputs"; p.mkdir(parents=True,exist_ok=True); return p

def assets():
    p=root()/"docs"/"assets"; p.mkdir(parents=True,exist_ok=True); return p

def _normalise_hf_token(value):
    """Return a usable token string, or None for unsupported/empty secret wrappers."""
    if isinstance(value, str):
        value = value.strip()
        return value or None
    if isinstance(value, dict):
        # Some notebook secret managers wrap values. Inspect only known token keys;
        # never stringify or print the complete object.
        for key in ("token", "value", "secret", "HF_TOKEN", "access_token"):
            candidate = value.get(key)
            if isinstance(candidate, str) and candidate.strip():
                return candidate.strip()
        return None
    # Some Colab secret wrappers expose a .value property, but that property
    # can itself raise (including TypeError) when the secret is unavailable or
    # the wrapper is not a plain-text secret. Treat that as unsupported and let
    # connect() fall back to the hidden prompt.
    try:
        candidate = getattr(value, "value", None)
    except Exception:
        candidate = None
    if isinstance(candidate, str) and candidate.strip():
        return candidate.strip()
    return None

def connect():
    # A malformed environment/Colab secret must not prevent the hidden manual
    # fallback. The token is never logged, displayed, or stored in this repo.
    token = _normalise_hf_token(os.environ.get("HF_TOKEN"))
    if not token:
        try:
            from google.colab import userdata
            token = _normalise_hf_token(userdata.get("HF_TOKEN"))
        except Exception:
            token = None
    if not token:
        token = _normalise_hf_token(getpass("Paste your Hugging Face READ token (input hidden): "))
    if not token:
        raise RuntimeError("Add HF_TOKEN as a plain-text Colab Secret with notebook access enabled.")
    c = duckdb.connect()
    c.execute("INSTALL httpfs")
    c.execute("LOAD httpfs")
    escaped = token.replace("'", "''")
    c.execute("CREATE OR REPLACE SECRET hf (TYPE huggingface, TOKEN '" + escaped + "')")
    del escaped
    del token
    return c

def load_frame():
    c=connect()
    try:
        q=f"""
        WITH s AS (
          SELECT CAST(report_date AS DATE) d, client_hash_id, content_hash_id,
            TRY_CAST(gsc_impressions AS DOUBLE) imp,
            TRY_CAST(gsc_clicks AS DOUBLE) clk,
            TRY_CAST(gsc_avg_position AS DOUBLE) pos
          FROM read_parquet('{DATA}')
          WHERE report_date>=DATE '2026-03-01' AND report_date<DATE '2026-04-01'
            AND gsc_data_available IS TRUE
            AND client_hash_id IS NOT NULL AND content_hash_id IS NOT NULL
        ), daily AS (
          SELECT d,client_hash_id,content_hash_id,SUM(COALESCE(imp,0)) imp,
            SUM(COALESCE(clk,0)) clk,AVG(CASE WHEN pos>0 THEN pos END) pos
          FROM s GROUP BY ALL
        ), p AS (
          SELECT client_hash_id,content_hash_id,
            SUM(CASE WHEN d<DATE '2026-03-16' THEN imp ELSE 0 END) gsc_impressions_pre15,
            SUM(CASE WHEN d<DATE '2026-03-16' THEN clk ELSE 0 END) gsc_clicks_pre15,
            AVG(CASE WHEN d<DATE '2026-03-16' THEN pos END) gsc_avg_position_pre15,
            COUNT(DISTINCT CASE WHEN d<DATE '2026-03-16' THEN d END) observed_days_pre15,
            SUM(CASE WHEN d>=DATE '2026-03-16' THEN imp ELSE 0 END) impressions_second_half,
            COUNT(DISTINCT CASE WHEN d>=DATE '2026-03-16' THEN d END) observed_days_second_half
          FROM daily GROUP BY client_hash_id,content_hash_id
        )
        SELECT *,CASE WHEN observed_days_pre15>0 AND observed_days_second_half>0
          AND impressions_second_half*1.0/observed_days_second_half
          <0.8*(gsc_impressions_pre15*1.0/observed_days_pre15)
          THEN 1 ELSE 0 END is_declining_proxy
        FROM p WHERE observed_days_pre15>0 AND observed_days_second_half>0
        """
        df=c.execute(q).df()
    finally: c.close()
    if df.empty: raise ValueError("No eligible March rows returned. Verify dataset access and partition.")
    numeric=FEATURES+["impressions_second_half","observed_days_second_half","is_declining_proxy"]
    for col in numeric: 
        if col!="gsc_ctr_pre15" and col in df: df[col]=pd.to_numeric(df[col],errors="coerce")
    df=df.replace([np.inf,-np.inf],np.nan)
    df["gsc_ctr_pre15"]=np.where(df.gsc_impressions_pre15>0,100*df.gsc_clicks_pre15/df.gsc_impressions_pre15,np.nan)
    df["position_band"]=pd.cut(df.gsc_avg_position_pre15,[0,3,10,20,np.inf],labels=["top_3","positions_4_10","positions_11_20","position_21_plus"],include_lowest=True)
    df["is_declining_proxy"]=df.is_declining_proxy.astype(int)
    if df.is_declining_proxy.nunique()!=2: raise ValueError("Only one proxy class in cohort; binary model metrics cannot be computed.")
    return df

def audit(df):
    assert set(FEATURES).issubset(df.columns)
    assert not (set(FEATURES)&FORBIDDEN)
    assert df.observed_days_pre15.gt(0).all()
    assert df[["client_hash_id","content_hash_id"]].notna().all().all()
    return {"rows":len(df),"clients":df.client_hash_id.nunique(),"proxy_rate":df.is_declining_proxy.mean(),"features":FEATURES}

def matrix(df):
    x=df[FEATURES].copy()
    for c in FEATURES: x[c]=pd.to_numeric(x[c],errors="coerce")
    x["gsc_impressions_pre15"]=np.log1p(x.gsc_impressions_pre15.clip(lower=0))
    x["gsc_clicks_pre15"]=np.log1p(x.gsc_clicks_pre15.clip(lower=0))
    return x.replace([np.inf,-np.inf],np.nan)

def model():
    return Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("lr",LogisticRegression(max_iter=2000,class_weight="balanced",solver="liblinear",random_state=42))])

def rule_scores(train,test):
    a=train.copy(); b=test.copy()
    for c in ["gsc_impressions_pre15","gsc_clicks_pre15","gsc_ctr_pre15","gsc_avg_position_pre15"]:
        a[c]=pd.to_numeric(a[c].astype("string"),errors="coerce")
        b[c]=pd.to_numeric(b[c].astype("string"),errors="coerce")
    bins=[0,3,10,20,np.inf]; labs=["top_3","positions_4_10","positions_11_20","position_21_plus"]
    a["band"]=pd.cut(a.gsc_avg_position_pre15,bins,labels=labs,include_lowest=True)
    b["band"]=pd.cut(b.gsc_avg_position_pre15,bins,labels=labs,include_lowest=True)
    ref=a.dropna(subset=["band"]).groupby("band",observed=True).agg(imp=("gsc_impressions_pre15","sum"),clk=("gsc_clicks_pre15","sum"))
    ref["ctr"]=np.where(ref.imp>0,100*ref.clk/ref.imp,np.nan)
    b["ref"]=pd.to_numeric(b.band.map(ref.ctr).astype("string"),errors="coerce")
    gap=((b.ref-b.gsc_ctr_pre15)/b.ref.abs().clip(lower=.05)).clip(0,1).fillna(0).to_numpy(float)
    q=float(a.gsc_impressions_pre15.dropna().quantile(.75))
    imp=b.gsc_impressions_pre15.fillna(0).clip(lower=0).to_numpy(float)
    pos=b.gsc_avg_position_pre15.to_numpy(float)
    ok=(imp>=q)&(pos>3)&(pos<=20)&b.ref.notna().to_numpy()&b.gsc_ctr_pre15.notna().to_numpy()
    s=np.zeros(len(b),float); s[ok]=np.log1p(imp[ok])*(1+gap[ok])
    return np.nan_to_num(s)

def p_at_k(y,s,k=50):
    y=np.asarray(y,int); s=np.asarray(s,float)
    if not len(y): return None
    ix=np.argsort(-np.nan_to_num(s,nan=-np.inf),kind="mergesort")[:min(k,len(y))]
    return float(y[ix].mean())

def ap(y,s):
    return float(average_precision_score(y,s)) if np.sum(y)>0 else None

def auc(y,s):
    return float(roc_auc_score(y,s)) if len(np.unique(y))==2 else None

def evaluate(df,grouped=True):
    y=df.is_declining_proxy.astype(int).reset_index(drop=True); x=matrix(df).reset_index(drop=True)
    if grouped:
        groups=df.client_hash_id.reset_index(drop=True); chosen=None
        splitter=GroupShuffleSplit(n_splits=50,test_size=.25,random_state=42)
        for tr,te in splitter.split(x,y,groups):
            if y.iloc[tr].nunique()==2 and y.iloc[te].nunique()==2: chosen=(tr,te); break
        if chosen is None: raise ValueError("No client-disjoint split with both classes found. Do not substitute a random split.")
        tr,te=chosen; name="client_grouped_holdout"
    else:
        tr,te=train_test_split(np.arange(len(df)),test_size=.25,random_state=42,stratify=y); name="stratified_random_diagnostic"
    a=df.iloc[tr].copy(); b=df.iloc[te].copy(); fitted=model(); fitted.fit(x.iloc[tr],y.iloc[tr])
    ps=fitted.predict_proba(x.iloc[te])[:,1]; rs=rule_scores(a,b); yt=y.iloc[te].to_numpy()
    overlap=len(set(a.client_hash_id)&set(b.client_hash_id))
    if grouped and overlap: raise AssertionError("Client overlap in grouped split.")
    m={"split":name,"train_rows":len(tr),"test_rows":len(te),"train_clients":a.client_hash_id.nunique(),"test_clients":b.client_hash_id.nunique(),"client_overlap":overlap,"test_proxy_rate":float(yt.mean()),"random_precision_at_50":float(yt.mean()),"rule_precision_at_50":p_at_k(yt,rs),"model_precision_at_50":p_at_k(yt,ps),"rule_average_precision":ap(yt,rs),"model_average_precision":ap(yt,ps),"rule_roc_auc":auc(yt,rs),"model_roc_auc":auc(yt,ps)}
    return {"metrics":m,"model":fitted,"train":a,"test":b,"y":yt,"model_scores":ps,"rule_scores":rs}

def evaluate_grouped_oof(df,n_splits=5):
    """Five-fold GroupKFold OOF evaluation; each client's rows stay in one fold."""
    from sklearn.model_selection import GroupKFold
    y=df.is_declining_proxy.astype(int).to_numpy()
    x=matrix(df).reset_index(drop=True)
    groups=df.client_hash_id.reset_index(drop=True)
    n_groups=groups.nunique()
    folds=min(int(n_splits),int(n_groups))
    if folds<2: raise ValueError("At least two client groups are required for grouped OOF.")
    model_oof=np.full(len(df),np.nan,dtype=float)
    rule_oof=np.full(len(df),np.nan,dtype=float)
    fold_rows=[]
    splitter=GroupKFold(n_splits=folds)
    for fold,(tr,te) in enumerate(splitter.split(x,y,groups),start=1):
        if len(np.unique(y[tr]))<2:
            raise ValueError(f"Fold {fold} training partition has only one class; grouped OOF is not estimable.")
        if np.isfinite(model_oof[te]).any() or np.isfinite(rule_oof[te]).any():
            raise AssertionError("A row was assigned to more than one OOF test fold.")
        fitted=model()
        fitted.fit(x.iloc[tr],y[tr])
        model_oof[te]=fitted.predict_proba(x.iloc[te])[:,1]
        rule_oof[te]=rule_scores(df.iloc[tr].copy(),df.iloc[te].copy())
        overlap=len(set(groups.iloc[tr])&set(groups.iloc[te]))
        if overlap: raise AssertionError(f"Client overlap in fold {fold}.")
        fold_rows.append({"fold":fold,"train_rows":len(tr),"test_rows":len(te),
                          "train_clients":groups.iloc[tr].nunique(),
                          "test_clients":groups.iloc[te].nunique(),
                          "client_overlap":overlap})
    if not np.isfinite(model_oof).all() or not np.isfinite(rule_oof).all():
        raise AssertionError("OOF predictions are incomplete or non-finite.")
    metrics={
        "split":"five_fold_client_grouped_oof",
        "folds":folds,
        "rows":int(len(df)),
        "clients":int(n_groups),
        "client_overlap":0,
        "test_proxy_rate":float(y.mean()),
        "random_precision_at_50":float(y.mean()),
        "rule_precision_at_50":p_at_k(y,rule_oof,50),
        "model_precision_at_50":p_at_k(y,model_oof,50),
        "rule_average_precision":ap(y,rule_oof),
        "model_average_precision":ap(y,model_oof),
        "rule_roc_auc":auc(y,rule_oof),
        "model_roc_auc":auc(y,model_oof)
    }
    return {"metrics":metrics,"model_scores":model_oof,"rule_scores":rule_oof,
            "y":y,"folds":fold_rows}

def ranked_queue(df,result):
    """Private row-level queue ordered by the OOF winner; IDs never enter public output."""
    m=result["metrics"]
    use_model=(
        m["model_precision_at_50"] is not None
        and m["rule_precision_at_50"] is not None
        and m["model_average_precision"] is not None
        and m["rule_average_precision"] is not None
        and m["model_precision_at_50"]>m["rule_precision_at_50"]
        and m["model_average_precision"]>m["rule_average_precision"]
    )
    score=result["model_scores"] if use_model else result["rule_scores"]
    q=df.copy()
    q["rank_score"]=np.asarray(score,dtype=float)
    q=q.sort_values("rank_score",ascending=False).reset_index(drop=True)
    q.insert(0,"rank",np.arange(1,len(q)+1))
    q["selected_ranker"]="logistic_model_grouped_oof" if use_model else "rule_baseline_grouped_oof"
    q["action"]="human_review_only"
    return q

def queue(df):
    s=rule_scores(df,df); z=df.copy(); z["score"]=s
    q=z[(z.gsc_impressions_pre15>=z.gsc_impressions_pre15.quantile(.75))&z.gsc_avg_position_pre15.gt(3)&z.gsc_avg_position_pre15.le(20)&z.gsc_ctr_pre15.notna()].copy()
    q=q.sort_values("score",ascending=False).reset_index(drop=True); q.insert(0,"rank",np.arange(1,len(q)+1))
    q["reason_code"]="high_visibility_striking_distance_review"; q["action"]="review_snippet_and_content"
    return q

def safe(v):
    if isinstance(v,dict): return {str(k):safe(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [safe(x) for x in v]
    if isinstance(v,(np.integer,)): return int(v)
    if isinstance(v,(np.floating,float)): return float(v) if np.isfinite(v) else None
    if isinstance(v,(np.bool_,)): return bool(v)
    return v

def write_json(path,obj):
    Path(path).parent.mkdir(parents=True,exist_ok=True); Path(path).write_text(json.dumps(safe(obj),indent=2,allow_nan=False))

def public_summary(df,result,q):
    bypos=df.groupby("position_band",observed=True).agg(rows=("is_declining_proxy","size"),proxy_rate=("is_declining_proxy","mean")).reset_index()
    quart=pd.qcut(df.gsc_impressions_pre15.rank(method="first"),4,labels=["Q1","Q2","Q3","Q4"])
    byvol=df.assign(volume_quartile=quart).groupby("volume_quartile",observed=False).agg(rows=("is_declining_proxy","size"),proxy_rate=("is_declining_proxy","mean")).reset_index()
    m=result["metrics"]
    use_model=(m["model_precision_at_50"] is not None and m["rule_precision_at_50"] is not None and m["model_average_precision"] is not None and m["rule_average_precision"] is not None and m["model_precision_at_50"]>m["rule_precision_at_50"] and m["model_average_precision"]>m["rule_average_precision"])
    return safe({"project":"FlyRank Search Intelligence — Lane 2","partition":"2026-03","feature_window":"2026-03-01 to 2026-03-15","proxy_window":"2026-03-16 to 2026-03-31","n_rows":len(df),"n_clients":df.client_hash_id.nunique(),"proxy_rate":df.is_declining_proxy.mean(),"metrics":m,"selected_ranker":"logistic_model_grouped_oof" if use_model else "rule_baseline_grouped_oof","position_bands":bypos.to_dict("records"),"volume_quartiles":byvol.to_dict("records"),"candidate_count":len(q),"privacy":"Aggregate only; hashed IDs and row-level records excluded."})

def build_paper(r):
    m=r["metrics"]
    def fmt(x): return "not available" if x is None else f"{x:.1%}"
    def dec(x): return "not available" if x is None else f"{x:.3f}"
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FlyRank Search Intelligence — Lane 2</title>
<style>body{font:16px/1.65 system-ui;max-width:900px;margin:40px auto;padding:28px;color:#182235}h1,h2{line-height:1.2}h2{margin-top:2em;border-bottom:1px solid #ddd}img{max-width:100%}table{border-collapse:collapse}td,th{padding:9px;border-bottom:1px solid #ddd;text-align:left}.note{color:#596579}</style><body>
<p class="note">SEARCH INTELLIGENCE · LANE 2 · REPRODUCIBLE RESEARCH</p><h1>Prioritizing pages for search-performance review</h1>
<h2>Abstract</h2><p>This study asks whether first-half search-performance signals can rank page-client pairs for review of a short-window impressions-decline proxy. It uses the March 2026 FlyRank internship warehouse, with features from 1–15 March and a proxy outcome from 16–31 March. A position-band CTR rule is compared with class-weighted logistic regression using five-fold client-grouped out-of-fold validation. Precision@50 is """+fmt(m["model_precision_at_50"])+""" for logistic regression, """+fmt(m["rule_precision_at_50"])+""" for the rule and """+fmt(m["random_precision_at_50"])+""" for the random reference. These retrospective results do not establish future decline or causal refresh impact.</p>
<h2>1. Introduction</h2><p>The goal is to prioritize human review of pages with potential search-performance opportunity. This is a ranking and triage task, not an automated content-refresh decision.</p><h2>2. Data</h2><p>Source: <a href="https://flyrank.ai">FlyRank ML Internship dataset</a>, table <code>fact_content_daily_performance</code>, March 2026 partition. Unit: client-hash/content-hash pair. Rows require GSC availability in both halves. The eligible cohort contains """+str(r["n_rows"])+""" pairs across """+str(r["n_clients"])+""" clients; proxy prevalence is """+fmt(r["proxy_rate"])+""".</p>
<h2>3. Methodology</h2><p>Label=1 when second-half daily-average GSC impressions are below 80% of first-half daily average. Five features only: first-half impressions, clicks, average position, CTR and observed days. Logistic regression uses median imputation, scaling and class weighting. The rule uses a training-only impression-weighted CTR reference within position bands. Identifiers are grouping keys only, not features.</p>
<h2>4. Validation</h2><p>Primary evidence is five-fold GroupKFold out-of-fold validation. Each client is held out in one fold, and the rule reference and model are fitted using that fold's training clients only. The random-ranking reference is the overall proxy prevalence. This is a single-month grouped validation, not temporal validation across months.</p>
<h2>5. Results</h2><table><tr><th>Ranker</th><th>Precision@50</th><th>Average precision</th><th>ROC AUC</th></tr><tr><td>Random reference</td><td>"""+fmt(m["random_precision_at_50"])+"""</td><td>"""+dec(m["test_proxy_rate"])+"""</td><td>—</td></tr><tr><td>Rule</td><td>"""+fmt(m["rule_precision_at_50"])+"""</td><td>"""+dec(m["rule_average_precision"])+"""</td><td>"""+dec(m["rule_roc_auc"])+"""</td></tr><tr><td>Logistic regression</td><td>"""+fmt(m["model_precision_at_50"])+"""</td><td>"""+dec(m["model_average_precision"])+"""</td><td>"""+dec(m["model_roc_auc"])+"""</td></tr></table><h3>Precision@50</h3><img src="assets/precision_at_k.png"><h3>Proxy rate by impression quartile</h3><img src="assets/volume_proxy_rates.png">
<h2>6. Limitations</h2><ul><li>The target is a retrospective short-window proxy, not a durable business outcome.</li><li>Requiring both observation windows creates an availability-selected cohort.</li><li>Only March 2026 is used; no out-of-month temporal holdout is available.</li><li>GSC metrics vary with demand, device mix, SERP features and measurement coverage.</li><li>Association does not prove that refreshing content recovers impressions or that an algorithm change caused a pattern.</li></ul>
<h2>7. Action playbook</h2><ol><li>Human-review high-visibility pages in positions 4–20 for intent match, title/meta clarity, freshness and SERP competition.</li><li>Check observation coverage and denominators before interpreting CTR gaps.</li><li>Compare CTR within position bands, not across unlike ranking positions.</li><li>Do not auto-refresh; require editorial approval.</li><li>Measure outcomes with a pre-specified follow-up and comparison design.</li></ol><p>The row-level review queue is local/private. This public paper contains aggregate findings only.</p>
<h2>8. Reproducibility</h2><p><a href="https://github.com/Mathilesh-E/flyrank-ml-internship/tree/main">Repository and notebooks</a>. Run W03 leakage check, W04 signal audit and baseline, W05 model, W06 validation, W07 playbook, then Capstone. Store Hugging Face access as a Colab Secret named HF_TOKEN; never commit credentials.</p>
<h2>9. Acknowledgments</h2><p>Built on the <a href="https://flyrank.ai">FlyRank ML Internship dataset</a>.</p><p class="note">Generated by the reproducible pipeline. No client names, domains, URLs, private queries or hashed IDs are published.</p></body></html>"""

def create_capstone(df,result,q):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a=assets(); r=public_summary(df,result,q); write_json(a/"capstone_results.json",r)
    m=r["metrics"]
    fig,ax=plt.subplots(figsize=(7,4)); ax.bar(["Random","Rule","Logistic"],[m["random_precision_at_50"],m["rule_precision_at_50"],m["model_precision_at_50"]]); ax.set_ylabel("Precision@50"); ax.set_title("Five-fold client-grouped out-of-fold evaluation"); fig.tight_layout(); fig.savefig(a/"precision_at_k.png",dpi=160); plt.close(fig)
    v=r["volume_quartiles"]; fig,ax=plt.subplots(figsize=(7,4)); ax.bar([str(x["volume_quartile"]) for x in v],[x["proxy_rate"] for x in v]); ax.set_ylabel("Proxy rate"); ax.set_title("Proxy rate by impression quartile"); fig.tight_layout(); fig.savefig(a/"volume_proxy_rates.png",dpi=160); plt.close(fig)
    q.to_csv(outdir()/"private_action_queue.csv",index=False)
    (root()/"docs"/"index.html").write_text(build_paper(r),encoding="utf-8")
    return r
