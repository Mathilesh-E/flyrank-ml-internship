# FlyRank Search Intelligence — rebuilt capstone

**Working branch:** `main`  
**Lane:** Lane 2 — Refresh / Content Opportunity Scoring  
**Research unit:** pseudonymized client-content pair  
**Dataset:** `FlyRank/internship-warehouse`, `fact_content_daily_performance`, March 2026 partition

This rebuild uses one shared implementation at `work/src/flyrank_pipeline.py`. The weekly notebooks are intentionally thin: each imports the same functions so the feature definition, baseline, validation and outputs cannot silently drift between notebooks.

## What is rebuilt

- W03 Feature Leakage Check — explicit decision-time boundary and leakage assertions.
- W04 Signal Audit — volume and position-band descriptive analysis.
- W04 Baseline Score — transparent training-reference CTR baseline and private review queue.
- W05 Model — Logistic Regression compared with the rule on a stratified random diagnostic split.
- W06 Validation Audit — primary client-grouped holdout; checks zero client overlap.
- W07 Action Playbook — local ranked queue and human-review steps.
- Capstone — grouped evaluation, aggregate-only result receipt, charts and research-paper HTML.
- CI — syntax, notebook JSON and synthetic categorical-data regression tests.

The earlier `w03_data_contract.ipynb` (the saved ML-04/data-contract work) is retained and not overwritten by this rebuild.

## Run order

1. Keep your completed ML-04 / `w03_data_contract.ipynb` saved.
2. Run [W03 Feature Leakage Check](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w03_feature_leakage_check.ipynb).
3. Run [W04 Signal Audit](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w04_signal_audit.ipynb).
4. Run [W04 Baseline Score](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w04_baseline_score.ipynb).
5. Run [W05 Model](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w05_model.ipynb).
6. Run [W06 Validation Audit](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w06_validation_audit.ipynb).
7. Run [W07 Action Playbook](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/w07_action_playbook.ipynb).
8. Run [Capstone](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/main/work/notebooks/capstone.ipynb).

### Authentication

In Google Colab, add a Secret named `HF_TOKEN`, paste your Hugging Face READ token into that secret, and enable notebook access. The token is never printed or written into the repository. The dataset is gated; successful access depends on the account having permission.

### What the pipeline measures

- Features: first-half impressions, clicks, average position, CTR and observed days (1–15 March).
- Proxy label: second-half daily-average impressions (16–31 March) below 80% of first-half daily average.
- Required coverage: at least one GSC-observed day in both windows.
- Baseline: top-quartile impressions, positions 4–20, ranked by visibility and CTR shortfall against training-only position-band reference.
- Model: median imputation, scaling and class-weighted Logistic Regression.
- W06 validation audit: separate 75/25 client-grouped holdout with a zero-overlap assertion.
- Final Capstone comparison: five-fold GroupKFold out-of-fold predictions, with each client held out once. The final ranker is selected only if the model beats the rule on both Precision@50 and average precision.
- W05 stratified random split is diagnostic only, not the final generalization estimate.

All CTR reference values used for model evaluation are learned from the training partition only. IDs are grouping keys, never model features. The private queue is saved to `work/outputs/private_action_queue.csv` and is gitignored.

## Deliverables created by Capstone

- `docs/assets/capstone_results.json` — aggregate-only metrics and cohort summaries.
- `docs/assets/precision_at_k.svg` — public Precision@50 comparison currently embedded in the paper.
- `docs/assets/capstone_results.json` — aggregate-only evaluation receipt. The reproducible Capstone generator can also emit PNG versions of the two charts, including proxy-rate-by-volume-quartile, when rerun.
- `docs/index.html` — research paper generated from the executed results.
- `work/outputs/private_action_queue.csv` — local/private queue containing pseudonymous IDs; do not publish.

The public paper contains aggregate metrics only. It does not publish client/content hashes, client names, domains, page URLs, private queries, raw exports or credentials.

## Publish and submit

1. Run Capstone successfully in Colab.
2. Keep the aggregate-only results receipt, public chart asset(s), and `docs/index.html` committed on `main`. Do not commit the private CSV.
3. Open [Repository Settings → Pages](https://github.com/Mathilesh-E/flyrank-ml-internship/settings/pages) and set **Build and deployment → Source** to **GitHub Actions**. Save if prompted. The included Pages workflow deploys the `docs/` folder.
4. Wait for the Pages workflow to succeed, open the deployed paper URL, and verify both charts load.
5. The canonical URL is `https://mathilesh-e.github.io/flyrank-ml-internship/`; it is already recorded on one line in `submission/paper_url.txt`. After deployment, open it and verify the paper and both PNG charts load.

## Honest limitations

This is a retrospective, one-month, GSC-only proxy analysis. It is not a verified long-term decline label, not a temporal holdout across months, not proof of Google's ranking algorithm, and not evidence that refreshing a page causes recovery. Recommendations are for human review only.

**Data credit:** Built on the [FlyRank ML Internship dataset](https://flyrank.ai).
