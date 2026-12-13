# Submission checklist

This folder contains the required `paper_url.txt`. Replace its placeholder only after the paper is deployed.

- [ ] Run the rebuilt notebooks using authorized Hugging Face access.
- [ ] Confirm W06 client-grouped holdout and Capstone five-fold GroupKFold evaluation complete.
- [ ] Inspect the aggregate-only metrics receipt and generated charts.
- [ ] Commit `docs/index.html`, `docs/assets/capstone_results.json`, `docs/assets/precision_at_k.png`, and `docs/assets/volume_proxy_rates.png`.
- [ ] Never commit `work/outputs/private_action_queue.csv`, raw exports, identifiers, or credentials.
- [ ] Enable GitHub Pages with GitHub Actions and verify the published page.
- [ ] Put the exact deployed paper URL on one line in `paper_url.txt`.

The code and paper structure are prepared, but data-derived metrics and the final URL require a successful run against the gated FlyRank dataset. Never replace missing metrics with estimates or invented values.
