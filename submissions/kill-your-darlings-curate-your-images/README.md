# Kill Your Darlings: Curate Your Images

**Portfolio:** FlyRank ML Internship  
**Assignment:** Week 3 · General AI Fluency  
**Branch:** `week-03-consistency-not-talent`  
**Identity kit:** Inter; Deep Slate `#172B3A`; Ink `#263238`; Warm White `#F7F8F6`; Muted Teal `#167C80`.

## Curation principle

This is an evidence-led data/ML portfolio. Images should help a reviewer understand the real workflow and outputs. The project’s genuine pipeline charts are the proof; decorative imagery is optional and should never compete with them.

**Final decision:** keep the five genuine pipeline charts; do not add a synthetic dashboard, synthetic metrics, stock-tech hero, or AI portrait. The Home page can use a clear headline and whitespace instead of a decorative hero image.

## Final image set — keepers

| Keeper | Portfolio placement | Why it belongs | Source |
|---|---|---|---|
| Top feature importance | Case Study → Model approach | Genuine model output showing relative feature importance. It is model-specific, not causal evidence. | [top_feature_importance.svg](../../../outputs/charts/top_feature_importance.svg) |
| Top reason codes | Case Study → Explainability | Shows the reason codes attached to ranked review candidates. | [top_reason_codes.svg](../../../outputs/charts/top_reason_codes.svg) |
| Action mix | Case Study → Review queue | Shows the distribution of suggested human-review actions. | [action_mix.svg](../../../outputs/charts/action_mix.svg) |
| Confidence mix | Case Study → Review queue | Shows confidence bands. These must not be described as certainty or guaranteed correctness. | [confidence_mix.svg](../../../outputs/charts/confidence_mix.svg) |
| Trend distribution | Case Study → Data overview | Shows the distribution of trend categories in the scored sample. | [trend_distribution.svg](../../../outputs/charts/trend_distribution.svg) |

These SVGs are genuine outputs already present in the repository’s `outputs/charts/` directory. Preserve the original data, labels and legends. Crop only excess whitespace and check legibility at mobile width.

A machine-readable inventory is provided in [image-manifest.csv](image-manifest.csv).

## Image map against the portfolio content map

### Home
- **Hero:** no decorative image. Use the one-line claim, a concise project introduction and whitespace.
- **Proof preview:** optionally show one genuine chart preview linking to the case study. Prefer feature importance or reason codes.
- Do not create a synthetic dashboard collage.

### Case Study — FlyRank Refresh Opportunity Model
- **Data overview:** trend distribution.
- **Model approach:** top feature importance.
- **Explainability:** top reason codes.
- **Review queue:** action mix and confidence mix.
- Add a genuine notebook or running-interface screenshot only after capturing the actual project and checking it for legibility and private data.

### About & Contact
- Keep the page text-first.
- Use a real, user-approved photograph only if one is supplied. No portrait was supplied for this assignment, so none is fabricated.

## Generated image rejected — discernment note

A generated abstract navy-and-teal technology hero concept was rejected. Although its palette loosely matched the identity kit, it communicated no project evidence and made the portfolio feel like a generic AI/SaaS landing page. The real charts are more credible and distinctive; a restrained headline and whitespace frame them better.

A generated portfolio/dashboard collage is also excluded because it could invent interface elements, metrics, page URLs or model results. No generated image is presented as a screenshot, chart, model output or portrait.

## Where real captures beat AI

- **Kept as real proof:** the five pipeline-generated SVG charts listed above.
- **Notebook / interface screenshots:** use only genuine captures of the actual notebook or running interface. Do not substitute AI-generated code-editor or dashboard screenshots. The current keeper set does not claim to contain a verified browser screenshot.
- **Portrait:** omitted because no real, approved portrait was supplied. Omission is better than fabricating a likeness.

## Identity and display rules

Use the identity kit consistently: Inter; Deep Slate `#172B3A`; Ink `#263238`; Warm White `#F7F8F6`; Muted Teal `#167C80`. Keep the canvas quiet, use teal sparingly, align chart captions consistently, and preserve labels and legends. Avoid gradients, glass effects, busy collages and stock-tech imagery.

## Accuracy note

The model report describes a bundled anonymized starter sample of 30,000 rows. Its reported Random Forest Precision@50 is 0.740 versus 0.240 for baseline rules. These are sample results, not live client impact or causal proof. The ranked queue is a reviewer aid, not an automatic publishing decision. Captions must preserve this context. See [model_report.md](../../../outputs/model_report.md).

## Final checks

- [x] Images map to real portfolio content needs.
- [x] Kept visuals are genuine project pipeline outputs.
- [x] Rejection rationale explains why the generated hero does not serve the proof.
- [x] Real-person image policy is explicit; no synthetic portrait is used.
- [ ] Capture a genuine notebook / running-interface screenshot if one is available and useful.
- [ ] Check chart-label legibility at mobile width before publishing.

## Evidence status

This folder contains the written curation record and image manifest. The five keeper SVGs remain in `outputs/charts/` and are linked above. A downloadable PDF evidence pack has **not** been created.
