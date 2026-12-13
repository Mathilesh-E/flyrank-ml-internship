# The Through-Line — Map Content & CTAs

**Prepared by:** Mathilesh E  
**Project:** FlyRank portfolio  
**Assignment:** Week 3 — The Through-Line: Map Content & CTAs

## 1. One-line claim

**I analyse website performance data and evaluate data-driven ranking approaches to help prioritise which pages should be reviewed first for potential content refresh.**

### Ten candidate claims considered

1. I analyse website performance data to help teams decide which pages deserve a content refresh review first.
2. I turn website performance signals into explainable page-priority recommendations for content refresh reviews.
3. I use data and machine learning to rank website pages for content refresh review.
4. I help content teams move from scattered performance metrics to a clear page-review shortlist.
5. I evaluate ranking approaches that make website content-refresh reviews more focused and explainable.
6. I combine search, traffic, freshness and engagement signals to prioritise pages for human review.
7. I build data-driven tools that help identify pages worth reviewing for content improvement.
8. I analyse page-level signals and compare ranking methods to support better content-refresh decisions.
9. I make website page-prioritisation more transparent by showing the signals behind each recommendation.
10. I use practical data analysis and model evaluation to support content teams deciding what to review next.

### Selection and sharpening

I chose option 1 as the clearest starting point because it names the data, the task and the practical outcome without overstating the project's maturity. I sharpened it to the final claim above by explicitly including evaluation of ranking approaches and retaining the important boundary: the output helps prioritise human review; it does not make or publish content decisions automatically.

**Audience:** Hiring managers considering entry-level Data Analyst or Machine Learning interns.  
**One primary action:** **Discuss this project.**

## 2. Content map

The site uses three pages. The strongest and most relevant evidence — the FlyRank page-prioritisation project — leads the case-study page and is previewed on Home.

### Page 1 — Home

**Purpose:** Make the claim immediately understandable and send the visitor to the strongest proof.

1. **Header / navigation** — Mathilesh E identity; Home, Case Study, About & Contact.
2. **Hero claim** — “Which website pages should be reviewed first for a content refresh?” Follow with the one-line claim and a short plain-language explanation of the FlyRank project.
3. **Primary CTA** — **Discuss this project** (the single portfolio-wide action; link to the contact section on About & Contact).
4. **Featured case-study preview** — FlyRank Refresh Opportunity Model: the problem, what was built, and what the ranked review queue is intended to help with.
5. **Evidence snapshot** — one genuine chart or small, verified result from the bundled sample report. Clearly label sample results and avoid implying live client impact.
6. **What the visitor can inspect** — brief links to the methodology, evaluation and repository in the case study.
7. **Footer** — repeat navigation and **Discuss this project**.

**Case placement:** Lead with FlyRank; do not dilute the home page with unrelated or unfinished work.  
**Page CTA:** **Discuss this project.**

### Page 2 — Case Study: FlyRank Refresh Opportunity Model

**Purpose:** Prove the claim with traceable work, explain the approach and its limitations.

1. **Case-study opening** — project title, one-sentence problem and status.
2. **At-a-glance summary** — intended user, task, data, approach, strongest verified sample result and key limitation.
3. **Problem and research question** — how to prioritise pages for potential content-refresh review using page-level performance signals.
4. **My role and workflow** — data preparation, exploratory analysis, baseline comparison, model evaluation and ranked-queue interpretation. Only claim tasks actually completed in the repository.
5. **Dataset and safeguards** — describe the anonymised/bundled sample, relevant fields and privacy treatment; link to the data dictionary.
6. **Approach** — feature preparation → rule-based baseline → model training → evaluation → ranked review queue with reason codes.
7. **Evidence gallery** — genuine repository charts: feature importance, reason codes, action mix, confidence mix and trend distribution. Each visual gets a caption explaining what it does and does not establish.
8. **Evaluation and findings** — report the metrics in the committed model report, label them as bundled-sample results, explain Precision@50 and compare against the baseline without claiming causality or live business impact.
9. **Example output** — a small anonymised queue example and reason codes, with sensitive identifiers excluded.
10. **Limitations and responsible use** — observational labels, sample-data limitations, no claim to model Google's ranking algorithm, no causal claim, and no automatic publishing. The queue supports human review only.
11. **Reproducibility and project links** — repository, setup instructions, notebooks and model report.
12. **Next steps / work in progress** — identify unfinished validation, further evaluation or deployment work as planned rather than completed.
13. **Closing CTA** — **Discuss this project.**

**Case placement:** This is the lead and currently strongest case. Do not add other cases above it until they have comparable, reviewable evidence.  
**Page CTA:** **Discuss this project.**

### Page 3 — About & Contact

**Purpose:** Give the visitor enough context to understand who did the work and how to start a conversation.

1. **Short introduction** — factual two- or three-sentence bio focused on current learning and the kind of analytical work demonstrated.
2. **Relevant skills** — list only tools and methods supported by coursework or repository evidence; distinguish working knowledge from advanced proficiency.
3. **Selected project link** — return to the FlyRank case study.
4. **Education and current learning** — concise, factual academic context.
5. **Contact details** — add a professional email address and GitHub profile once verified and approved for public display.
6. **Portrait decision** — use a genuine, current photo only if one is available and the owner wants it public. Do not use an AI-generated face or a stock-photo substitute. Until then, keep the section text-first.
7. **Closing CTA** — **Discuss this project.**

**Case placement:** No second case is added until another project has a complete problem, method, evidence, evaluation and limitations.  
**Page CTA:** **Discuss this project.**

## 3. CTA system

The one action chosen in the earlier portfolio-planning work is **Discuss this project**. It remains the primary CTA on every page.

- Home: opens the contact destination on About & Contact.
- Case Study: opens the same contact destination.
- About & Contact: opens the approved email/contact method.
- Header/footer: use the same wording and destination; do not introduce competing primary buttons such as “Hire me”, “Download CV” or “Explore more”.

Secondary text links (for example, “Read the case study” or “View the repository”) are navigation/evidence links, not competing primary CTAs.

## 4. Proof still to gather

| Proof item | Status | Where it belongs | What is needed |
|---|---|---|---|
| Repository and source notebooks | Available in repo | Case Study | Verify links and make sure the public branch contains the intended final work. |
| Model report and bundled-sample metrics | Available in repo; sample results only | Case Study | Re-run before public launch and label sample results clearly. |
| Genuine chart exports | Available in `outputs/charts/` | Case Study | Check legibility at portfolio display size and add accurate captions. |
| Real notebook screenshots | Still to capture | Case Study | Capture actual executed notebook sections showing preparation, evaluation and interpretation; crop tightly and remove irrelevant UI. |
| Real ranked-queue example | Available as sample CSV; public-safe excerpt still to prepare | Case Study | Select a small anonymised excerpt and explain reason codes; do not expose identifying or sensitive records. |
| Reproducibility proof | Needs final verification | Case Study | Test setup instructions from a clean environment and capture the successful run if feasible. |
| Live portfolio/demo URL | Not yet supplied/verified | Home and Case Study | Add only after deployment and test the public URL. |
| Fresh validation / stronger holdout evidence | Further work required before making stronger claims | Case Study | Re-run the pipeline and document evaluation scope, limitations and any changes. |
| Professional headshot | Not provided | About & Contact | Take/use a genuine photo only if comfortable publishing it; otherwise remain text-first. |
| Public contact email | Needs owner verification | About & Contact | Confirm the exact professional email address before publishing. |
| Testimonial or external endorsement | Not available | Optional; not a launch blocker | Add only if a genuine, permissioned testimonial exists. |
| Internship work still in progress | Not yet evidenced as a completed portfolio case | Case Study / future work | Add only after the work is finished, approved for public sharing and supported by evidence. |

## 5. Build order and launch gate

1. Build Home around the claim and the FlyRank case-study preview.
2. Build the Case Study page first in terms of proof depth; it is the portfolio's strongest evidence.
3. Build About & Contact with verified facts and a working contact destination.
4. Test every CTA and repository link.
5. Do not publish unsupported metrics, invented testimonials, synthetic project screenshots or unfinished internship work as completed results.

**Launch rule:** The portfolio can launch with a text-first About page and a clearly labelled sample-results case study. A live demo, portrait and testimonial are not blockers. Fresh validation, real notebook captures, accurate captions and a working contact destination should be completed before making stronger public claims.

---

*This map is a content and evidence plan. It distinguishes existing repository artifacts from proof that still needs to be captured or verified; it does not claim that unfinished work is complete.*
