# Week 3 — Consistency, Not Talent

## 1. One-line claim
I turn website performance signals into explainable page-priority recommendations for content refresh reviews.

Audience: hiring managers recruiting entry-level Data Analyst / ML interns.
Primary action: Discuss this project.

## 2. Content map

### Home
1. Navigation: Home · Case Study · About & Contact.
2. Headline: Which pages should you review first for a content refresh?
3. Two-line explanation of the anonymized FlyRank page-prioritisation project.
4. Proof snapshot: bundled sample report shows Random Forest Precision@50 0.740 vs baseline rules 0.240; label as sample results and re-run before public launch.
5. Link to case study.
6. CTA: Discuss this project.

### Case Study — FlyRank Refresh Opportunity Model
1. Summary: problem, intended user, approach, strongest result, limitation, status.
2. Problem and research question.
3. Dataset and privacy safeguards.
4. Method: feature preparation → rule baseline → tree / logistic regression / random forest → client-holdout evaluation → ranked review queue.
5. Real charts and notebook captures with explanations.
6. Model metrics: Precision@50, ROC AUC, average precision, recall, F1.
7. Anonymized queue example and reason codes.
8. Limitations: observational labels; no causal claims; no automated publishing; no claim to predict Google's algorithm.
9. Repository and reproducibility instructions.
10. CTA: Discuss this project.

### About & Contact
1. Factual two-sentence bio.
2. Skills supported by project evidence.
3. Education / current learning.
4. GitHub and approved professional contact.
5. Real headshot only if wanted; do not synthesize a portrait.
6. CTA: Discuss this project.

### Still need to gather
- [ ] Fresh screenshots of notebooks running end-to-end.
- [ ] Clean, anonymized ranked-queue screenshot.
- [ ] Model-comparison output screenshot.
- [ ] Short demo recording or live demo, if created.
- [ ] Real headshot and public contact detail, if used.
- [ ] Re-run pipeline and verify all reported metrics.

## 3. Identity kit

- Heading font: Inter 600/700.
- Body font: Inter 400/500.
- Deep slate: #172B3A (headings).
- Slate: #344955 (body).
- Warm white: #F7F8F6 (page background).
- White: #FFFFFF (cards).
- Muted teal: #167C80 (links / single accent).
- Mist: #DCE5E2 (borders).

Spacing: 8 / 16 / 24 / 32 / 48 / 64 px. Keep a consistent content width, left alignment, generous whitespace and restrained card styling. Avoid gradients, decorative animation and multiple competing accents.

Style note: Quiet, analytical and evidence-led: warm white space, deep slate type and one muted teal accent make the site feel clear and dependable. Real charts, model outputs and project screenshots provide the visual interest; the portfolio design stays understated so the work remains the focus.

Logo/favicon: see identity-kit.svg and favicon.svg in this folder.

## 4. Curated image set

Use real project evidence:
- ../../outputs/charts/top_feature_importance.svg — model signals.
- ../../outputs/charts/top_reason_codes.svg — why pages enter the review queue.
- ../../outputs/charts/action_mix.svg — suggested human review actions.
- ../../outputs/charts/confidence_mix.svg — confidence bands, not certainty.
- ../../outputs/model_report.md — traceable source for metrics and context.
- Add fresh notebook and queue screenshots after re-running the project.

Rejected image note: I rejected a proposed glowing AI-brain / neural-network hero image because it is generic, louder than the project evidence and does not explain this specific content-prioritisation work. A clear headline and genuine charts are more credible. Do not use generated imagery as a substitute for real outputs or a real portrait.

## 5. Honest proof checks
The committed bundled report describes 30,000 anonymized rows and reports Random Forest Precision@50 = 0.740 versus baseline rules = 0.240. These are starter-sample results, not proof of live client impact. Verify with a fresh run before publishing. The ranked queue is a reviewer aid, not an automatic publishing decision.

## Links
- https://github.com/Mathilesh-E/flyrank-ml-internship
- https://github.com/Mathilesh-E/flyrank-ml-internship/blob/main/outputs/model_report.md
- https://aifluency.flyrank.ai/week-03
