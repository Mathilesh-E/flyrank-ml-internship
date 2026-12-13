# Capstone submission checklist

## Submission links
- **Primary GitHub repository:** https://github.com/Mathilesh-E/flyrank-ml-internship
- **Published research paper URL:** https://mathilesh-e.github.io/flyrank-ml-internship/
- **Required one-line URL file:** [paper_url.txt](paper_url.txt)

## Deliverable files
- [All weekly and capstone notebooks](../work/notebooks/)
- [Shared analysis and modeling pipeline](../work/src/flyrank_pipeline.py)
- [Research paper HTML](../docs/index.html)
- [Aggregate results receipt](../docs/assets/capstone_results.json)
- [Precision@50 chart](../docs/assets/precision_at_k.svg)
- [GitHub Pages deployment workflow](../.github/workflows/pages.yml)

## What to submit
1. Paste the **GitHub repository URL** into the portal's repository/project submission field.
2. Paste the **published research paper URL** into the portal's paper/deployed-artifact field.
3. If a file upload is required for the paper URL, attach `paper_url.txt`.
4. Do not upload or commit `work/outputs/private_action_queue.csv`, raw exports, credentials, or row-level identifiers.

## Deployment
The GitHub Pages workflow is configured to publish the `docs/` folder. In GitHub, open **Settings → Pages** and ensure **Build and deployment → Source** is set to **GitHub Actions**. Then open **Actions → Deploy research paper to GitHub Pages** and confirm the latest run is green. Only treat the paper URL above as live after it opens successfully and the chart loads.
