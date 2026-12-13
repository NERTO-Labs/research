# NERTO Labs — Scientific Research Methodology

Version 0.1.1 | Proposed initial research standard | December 2026

This is how NERTO Labs plans, runs, records and publishes research. The [research principles](PRINCIPLES.md) say what we value; this document says how we work.

Changes in 0.1.1: wording and layout, plus a source credit for the 4D framework. No rule was added, removed or changed.

## 1. Purpose and classifications

The goal is reliable, reproducible and useful knowledge, built on claims that can be proven false.

Each piece of work is one of these types:

| Type | Aim |
|---|---|
| Fundamental research | New understanding |
| Applied research | Solve a defined problem |
| Experimental engineering | Build and evaluate systems |
| Replication | Test prior findings |
| Exploratory research | Generate questions |

Engineering success is not automatically a scientific discovery. First-principles reasoning complements prior evidence; it does not replace it.

## 2. Research lifecycle

| Stage | Required output |
|---|---|
| Observation | The phenomenon, its conditions, supporting evidence and unknowns |
| Problem definition | Scope, constraints, significance and exclusions |
| Literature review | Search strategy, inclusion criteria, source notes, contradictions and the gap |
| Research question | An answerable question that names the system, variables and constraints |
| Hypothesis | A falsifiable prediction, null and alternative hypotheses where appropriate, and what would disprove it |
| Experimental design | Timestamped protocol, baselines, controls, metrics and analysis plan |
| Experimentation | Immutable raw observations, configuration, provenance, run IDs and deviations |
| Analysis | Effect sizes, uncertainty, alternative explanations and practical relevance |
| Validation | Repeat runs, sensitivity tests, ablations and independent review when feasible |
| Publication | Methods, results, limitations, artifacts, disclosures and status |

- Exploratory research does not need a formal hypothesis.
- Label any hypothesis formed after seeing the data (post hoc).
- Record a confirmatory protocol in a Git commit or research registry before collecting the data it covers.
- Document every change. Never rewrite history to hide a deviation.

## 3. Experimental protocol

Before a confirmatory experiment, define:

- independent, dependent and controlled variables
- relevant baselines
- hardware and software settings
- datasets, sampling and randomization
- sample size, and the reasoning behind it
- primary and secondary metrics
- analysis methods and how uncertainty will be estimated
- likely confounders
- failure criteria, stopping rules and exclusion rules
- the practical margin that counts as success

When running and analysing:

- Use paired designs when appropriate.
- Report effect sizes and uncertainty, not only p-values.
- Failing to reject a null hypothesis does not prove it.
- Keep development and final evaluation data separate, and never tune on the held-out set.
- Keep failed, negative and inconclusive results.

## 4. Computational AI standards

For computational AI work, record:

- **Model provenance:** source URL, architecture, parameter count (if known), exact revision, format, quantization, license, checksums, tokenizer and inference engine version.
- **Environment:** CPU and GPU, actual RAM and VRAM, storage, OS, drivers, runtime, dependencies or container digest, power limits, network requirements and, where they matter, thermal conditions.
- **Inference settings:** prompt templates, system instructions, context, generation limits, sampling, seeds, concurrency, batch size, offloading, KV cache, retrieval, tools and fallback policy. Seeds alone do not guarantee identical results across environments.
- **Data:** origin, version, license, how representative it is, duplicates, leakage, contamination and handling of personal data. Say so when it is unknown whether a model saw the data during training.
- **Baselines:** relevant, reasonably optimized, comparable and reproducible. Match model, task and resource conditions where possible, explain any differences, and avoid deliberately weak baselines.
- **Ablations:** isolate components, control for extra resource use and evaluate alternatives.
- **Metrics:** use only those that apply, such as objective correctness, task success, retrieval precision and recall, hallucination rate (with a defined rubric), agent and tool reliability, latency, throughput, peak host and device memory, power or energy, and cost. Define how each is collected and what the measurement covers.
- **AI judges:** where practical, calibrate them against deterministic tests or human assessment. Document the judge's configuration, bias and uncertainty. Agreement between models does not establish ground truth.

## 5. Evidence levels

Evidence levels label how strong the evidence behind a claim is. This is NERTO Labs' own scale, not an external standard, and the levels are shown publicly in the README and proposals. A level is our own assessment: it does not mean an outside body has checked or certified the finding.

| Level | Meaning |
|---|---|
| E0 | Speculation or untested possibility |
| E1 | Defined testable hypothesis |
| E2 | Preliminary observations or experimental evidence |
| E3 | Controlled internal validation |
| E4 | Documented internal reproduction |
| E5 | Independent reproduction or replication, with external evidence |

- A level describes where the evidence comes from and how far it has got. It is not a guarantee of truth or a probability.
- Record contradictory evidence, uncertainty and quality separately.
- Peer review is tracked separately.
- An inconclusive controlled experiment is still an experiment, but it is not evidence for the hypothesis.

## 6. Research maturity levels

Research maturity levels (RML) track how far a project has progressed. Like the evidence levels, this is NERTO Labs' own scale and our own assessment, not an external certification.

| Level | Milestone |
|---|---|
| RML-0 | Idea or observation |
| RML-1 | Problem definition and literature review |
| RML-2 | Formal question and hypothesis |
| RML-3 | Experimental protocol established |
| RML-4 | Preliminary experiments completed |
| RML-5 | Controlled experiments completed |
| RML-6 | Internal validation completed |
| RML-7 | Public research report released |
| RML-8 | Independent reproduction or replication achieved |

- Do not raise a project's maturity just because a document or an agent-generated plan exists.
- Maturity does not measure scientific correctness.

## 7. Reproducibility and artifacts

Each project keeps:

- proposal and review
- protocol
- source code
- environment lock file or configuration
- model and data manifests
- raw outputs and derived results
- analysis scripts
- report and reproduction instructions

Rules:

- Record the exact Git commit and artifact checksums where practical.
- Keep large or restricted originals outside Git, with manifests and access conditions.
- Generate tables and figures from scripts.
- Distinguish repeatability (same setup) from independent replication.
- Disclose restrictions and missing artifacts.

## 8. AI-assisted research and the 4D framework

AI may help with discovery, hypotheses, design, implementation, statistics, critique, reporting and reproducibility checks. AI output is not evidence on its own, and the human researcher stays accountable.

The 4D framework is adapted from the AI Fluency Framework by Rick Dakan (Ringling College of Art and Design) and Joseph Feller (University College Cork), taught in Anthropic's course [AI Fluency: Framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) (see the lesson [The 4D Framework](https://academy.claude.com/courses/ai-fluency-framework-foundations/the-4d-framework); accessed 2026-12-12). The definitions below are NERTO Labs' adaptation for research work, not the original wording.

- **Delegation:** decide what to assign based on capability, consequences, access, human expertise and how it will be verified.
- **Description:** give the research objective, context, constraints, sources, protocol, expected output and acceptance criteria.
- **Discernment:** verify sources at their origin, code and tests, mathematics, data integrity, bias, interpretation and alternatives.
- **Diligence:** document AI involvement, ensure privacy and ethical conduct, and approve final claims.

For AI agents:

- Log assigned objectives, instructions, model and tool versions, external sources, experiments, files changed, errors, resources used and review decisions.
- Set explicit permissions and budget limits.
- Require human approval for publication, external actions and material protocol changes.
- No silent edits to raw evidence or confirmatory criteria.
- Rely on versioned records and structured retrieval, not conversational memory.
- In reports, disclose material AI tasks, the models and tools used, and how a human verified the output.
- AI must not be an accountable author.

## 9. Governance and safety

For each project, identify the responsible researcher, project ID, classification, maturity, objectives, funding, conflicts of interest and approval requirements.

- Check employment and IP obligations before releasing work.
- Do not use employer resources or proprietary data without authorization.
- Human subjects, biological or medical data and sensitive personal information require a separate ethics, privacy and regulatory assessment.
- Protect credentials and restricted material, and collect only the data you need.

## 10. Documentation and versioning

| Record | ID format | Example |
|---|---|---|
| Project | `NERTO-RP-NNN` | `NERTO-RP-001` |
| Experiment | `NERTO-RP-NNN-EXP-NNN` | `NERTO-RP-001-EXP-001` |
| Report | `NERTO-TR-YYYY-NNN` | `NERTO-TR-2026-001` |
| Dataset | `NERTO-DS-NNN` | `NERTO-DS-001` |

- Log entries record the date, researcher, objective, sources, observations, decisions, failures, open questions and next steps.
- Git tracks reviewed changes. Never commit secrets or large model weights.
- Correct records openly, not silently.

## 11. Publication and continuous improvement

- A report includes an abstract, introduction, related work, questions or hypotheses, methods, results, discussion, limitations, conclusion, references, artifacts, funding and conflicts, and an AI disclosure.
- Label each output accurately: working note, proposal, preliminary result, technical report, preprint or peer-reviewed paper.
- Choose licenses only after checking third-party rights.
- Keep useful negative results.
- Version changes to this methodology and explain them. Never hide deviations after the fact.

## 12. External reference starting points

- [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [AI Fluency Framework (the 4D framework), by Rick Dakan and Joseph Feller](https://academy.claude.com/courses/ai-fluency-framework-foundations)
- [Center for Open Science](https://www.cos.io/)
- [Open Science Framework](https://osf.io/)

These are starting points, not certifications, affiliations or claims of compliance. See the [reference plan](references/README.md) for how sources are checked.
