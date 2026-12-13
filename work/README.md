# FlyRank Search Intelligence — Capstone workspace

**Current build branch:** `capstone-rebuild`  
**Original working branch:** `week-04-baseline-action-score` (kept intact as a backup)  
**Lane:** Lane 2 — Refresh / Content Opportunity Scoring

This repository contains the assignment notebooks, the research-paper page, and the reproducible capstone workflow. The capstone ranks page-client candidates for **human review** using March 2026 Google Search Console signals. It does not predict Google's ranking algorithm or prove that refreshing a page causes traffic recovery.

## Current delivery status

- [x] Research question and lane defined.
- [x] Data contract documented: March 1–15 features; March 16–31 short-window proxy.
- [x] Transparent baseline and Logistic Regression workflows present.
- [x] Client-grouped out-of-fold validation and action-playbook workflow present.
- [x] Research-paper page and reproducibility links present.
- [ ] Run the full workflow with authorized FlyRank dataset access.
- [ ] Verify the grouped out-of-fold results and inspect the ranked queue.
- [ ] Commit the public-safe metrics receipt and aggregate chart images to `docs/assets/`.
- [ ] Run the capstone notebook top-to-bottom and save its outputs.
- [ ] Enable GitHub Pages and replace the placeholder in `submission/paper_url.txt`.

**Important:** no model metric or ranked recommendation is treated as verified until the notebooks have been run against the gated dataset. The paper intentionally shows blank metrics until the result receipt exists. Do not invent or manually type results.

## Run order

Open each notebook in Colab from the links below and run top-to-bottom:

1. ML-04 — data contract and leakage demonstration.
2. ML-07 — transparent baseline and signal audit.
3. ML-08 — Logistic Regression comparison (preliminary random split only).
4. ML-09 — client-grouped validation and audit.
5. ML-10 — grouped out-of-fold scoring, final ranker selection, action queue, public-safe JSON, and aggregate charts.
6. Capstone — assembles the final evidence and checks the research-paper claims.

Add a Hugging Face **READ** token as a Colab Secret named `HF_TOKEN`. Never paste credentials into notebook cells, chat, or Git. The raw ranked queue contains pseudonymous identifiers and must remain local; only aggregate public-safe outputs belong in `docs/assets/`.

## Notebook index

| Notebook | Assignment | Colab |
|---|---|---|
| ML-04 Data contract | Feature/label contract, three source checks, leakage demo | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/w03_data_contract.ipynb) |
| ML-07 Baseline | Signal audit and transparent action score | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/w04_baseline_score.ipynb) |
| ML-08 Model | Logistic Regression and baseline comparison | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/w05_model.ipynb) |
| ML-09 Validation | Client-grouped holdout and validation audit | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/w06_validation_audit.ipynb) |
| ML-10 Action playbook | Grouped OOF scores, selected ranker, queue, charts, receipt | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/w07_action_playbook.ipynb) |
| Capstone | Final research narrative and reproducibility checks | [Open in Colab](https://colab.research.google.com/github/Mathilesh-E/flyrank-ml-internship/blob/capstone-rebuild/work/notebooks/capstone.ipynb) |

## Research paper

The paper source is [`docs/index.html`](../docs/index.html). It contains the research question, data contract, methodology, result placeholders, limitations, ranked-action framework, reproducibility links, and FlyRank data credit. The published page must be refreshed after ML-10 creates:

- `docs/assets/capstone_results.json`
- `docs/assets/precision_at_k.png`
- `docs/assets/volume_proxy_rates.png`

The receipt must contain aggregate values only. Never publish client/content hashes, domains, URLs, page titles, private queries, raw exports, or credentials.

## Submission

After enabling GitHub Pages for the `capstone-rebuild` branch (folder `/docs`), copy the exact deployed URL into `submission/paper_url.txt` as a single line. Do not submit the placeholder.

## Research framing

The proxy is 1 when second-half daily-average GSC impressions are below 80% of first-half daily average. The five model features are first-half impressions, clicks, average position, CTR, and observed days. The cohort requires GSC observations in both halves. The study is observational and one-month only; grouped-by-client validation does not establish future-month generalisation or causal refresh impact.

**Data credit:** Built on the [FlyRank ML Internship dataset](https://flyrank.ai).
