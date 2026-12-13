# Smart Data Analyst — Portfolio Case Study

> **Status:** Publication-ready draft. The source repository and screenshots were inspected on 14 December 2026. The public deployment was not independently reachable during this review, and this page has not yet been added to the owner's existing portfolio.

## At a glance

- **Project:** Smart Data Analyst
- **Type:** Full-stack data analytics web application
- **Repository:** [Mathilesh-E/Smart_Data_Analyst](https://github.com/Mathilesh-E/Smart_Data_Analyst)
- **Demo URL supplied for the project:** https://smart-data-analyst-0d1w.onrender.com/
- **Evidence reviewed:** project README, frontend package manifest, repository structure, and committed application screenshots.

## The problem

Exploring a dataset often means moving between separate tools for understanding its structure, checking data quality, cleaning values, building visualisations, running statistical analysis, experimenting with machine-learning methods, and preparing a report. That fragmented workflow can make it harder to move from raw data to a clear, shareable analysis.

Smart Data Analyst was built to bring these stages into one application: a user can inspect a dataset, investigate quality issues, transform data, explore patterns, apply analytical methods, and export results from a connected workflow.

## What I built

I developed Smart Data Analyst as a full-stack analytics application. The repository documents a React 19 and Vite frontend, with Tailwind CSS and charting libraries, connected to a Python FastAPI backend. The backend stack listed in the project README includes pandas, NumPy, SciPy, scikit-learn, and ReportLab.

The application is organised into 12 analytical areas:

1. **Executive dashboard** — dataset KPIs, attribute summaries, and health observations.
2. **Data explorer** — interactive table, search, categorical filters, and column profiles.
3. **Quality and outliers** — missingness summaries, IQR-based outlier inspection, and normality tests.
4. **Cleaning and transforms** — deduplication, imputation, standardisation, logarithmic transforms, and binning.
5. **Custom visualiser** — configurable bar, line, area, and scatter charts.
6. **Pivot matrix** — grouped summaries with a companion visual breakdown.
7. **Statistical correlation EDA** — descriptive statistics, correlation views, and frequency distributions.
8. **Hypothesis testing** — Welch's t-test, Mann–Whitney U, and chi-square independence testing.
9. **Unsupervised analysis** — K-means clustering, PCA projections, and Isolation Forest anomaly detection.
10. **Temporal analysis** — time-based resampling, moving averages, and period-over-period trends.
11. **Predictive modelling** — classification and regression workflows with feature-importance visualisation.
12. **Export centre** — PDF reports, cleaned CSV files, and Excel workbooks.

The aim was not just to display charts. The application connects data inspection, preparation, analysis, modelling, and export in one product experience.

## What came of it

The repository contains a substantial application codebase, a frontend package manifest, backend modules, test files, and a set of 16+ named interface screenshots covering the dashboard, explorer, quality checks, cleaning, visualisation, pivoting, EDA, hypothesis testing, clustering, time trends, predictive modelling, and exports.

The project README documents an automated test command:

```bash
python -m pytest tests/ -v
```

It also states that 19 tests pass. **That is a claim in the repository README, not a fresh test run performed for this case study.** The test directory also contains separate API test coverage, so the README's stated count should be reconciled with the full suite before presenting a final test total.

The project has a demo URL, but it could not be independently opened during this review. It is therefore included as a supplied project link, not described here as a currently verified live deployment.

### Evidence links

- [Source repository](https://github.com/Mathilesh-E/Smart_Data_Analyst)
- [Project README and documented capabilities](https://github.com/Mathilesh-E/Smart_Data_Analyst/blob/main/Smart_Data_Analyst/README.md)
- [Application screenshots](https://github.com/Mathilesh-E/Smart_Data_Analyst/tree/main/Smart_Data_Analyst/screenshots)
- [Frontend package manifest](https://github.com/Mathilesh-E/Smart_Data_Analyst/blob/main/Smart_Data_Analyst/frontend/package.json)
- [Backend server](https://github.com/Mathilesh-E/Smart_Data_Analyst/blob/main/Smart_Data_Analyst/server.py)
- [Backend API module](https://github.com/Mathilesh-E/Smart_Data_Analyst/blob/main/Smart_Data_Analyst/api.py)
- [Test directory](https://github.com/Mathilesh-E/Smart_Data_Analyst/tree/main/Smart_Data_Analyst/tests)
- [Demo URL supplied with the project](https://smart-data-analyst-0d1w.onrender.com/)

## Verification notes before external portfolio publication

The following items are intentionally not overstated:

- **Live demo:** availability was not verified in this review.
- **Automated tests:** the README reports 19 passing tests, but no fresh test execution was performed.
- **Architecture consistency:** the repository includes both the documented React/FastAPI implementation and Streamlit-related files/directories (including `app.py` and `.streamlit`). Confirm whether these are legacy artifacts or still part of the supported product before making a definitive architecture claim on the public portfolio.
- **Impact metrics:** no user counts, time saved, accuracy improvements, or performance benchmarks were supplied, so none are claimed.
- **Personal contribution:** this draft describes the project at product level. Before publishing, confirm the exact individual contribution and whether any work was collaborative.

## Suggested portfolio card

**Smart Data Analyst**  
*A full-stack analytics workspace that brings data exploration, cleaning, statistical analysis, machine learning, and reporting into one application.*

**Buttons:** View project · View source

---

**Editorial note:** This draft uses the requested three-part structure — Problem → What I did → What came of it — and is ready to adapt to the existing portfolio's visual style. It is not marked as published until the portfolio entry is live and its public URL has been checked.
