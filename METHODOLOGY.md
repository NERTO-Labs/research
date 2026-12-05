# NERTO Labs — Scientific Research Methodology

Version 0.1.0 | Proposed initial research standard | December 2026

## 1. Purpose and classifications

Produce reliable, reproducible and useful knowledge based on falsifiable claims. Distinguish fundamental research (new understanding), applied research (defined problems), experimental engineering (build and evaluate systems), replication (test prior findings), and exploratory research (generate questions). Engineering success is not automatically a scientific discovery. First-principles reasoning complements, not replaces, prior evidence.

## 2. Research lifecycle

| Stage | Required output |
|---|---|
| Observation | Phenomenon, conditions, supporting evidence and unknowns |
| Problem definition | Scope, constraints, significance and exclusions |
| Literature review | Search strategy, inclusion criteria, source notes, contradictions and gap |
| Research question | Answerable question identifying system, variables and constraints |
| Hypothesis | Falsifiable prediction, null/alternative where appropriate, disconfirmation criteria |
| Experimental design | Timestamped protocol, baselines, controls, metrics and analysis plan |
| Experimentation | Immutable raw observations, configuration, provenance, run IDs and deviations |
| Analysis | Effect sizes, uncertainty, alternative explanations and practical relevance |
| Validation | Repeat runs, sensitivity tests, ablations and independent review when feasible |
| Publication | Methods, results, limitations, artifacts, disclosures and status |

Exploratory research need not have a formal hypothesis. Post-hoc hypotheses must be labeled. Confirmatory protocols should be recorded in a Git commit or research registry before the relevant data are collected. Changes must be documented; never rewrite history to conceal deviations.

## 3. Experimental protocol

Define independent/dependent/controlled variables, relevant baselines, hardware and software settings, datasets, sampling and randomization, sample size rationale, primary and secondary metrics, analysis methods, uncertainty estimates, confounders, failure criteria, stopping and exclusion rules. Set practical success margins before confirmation. Use paired designs when appropriate. Report effect sizes and uncertainty, not only p-values. Failure to reject a null does not prove it. Separate development and final evaluation data; do not tune on the held-out set. Preserve failed, negative and inconclusive results.

## 4. Computational AI standards

- Model provenance: source URL, architecture, parameter count if known, exact revision, format, quantization, license, checksums, tokenizer and inference engine version.
- Environment: CPU/GPU, actual RAM/VRAM, storage, OS, drivers, runtime, dependencies/container digest, power limits, network requirements and thermal conditions where material.
- Inference: prompt templates, system instructions, context, generation limits, sampling, seeds, concurrency, batch, offload, KV-cache, retrieval, tools and fallback policy. Seeds do not guarantee deterministic results across environments.
- Data: origin, version, license, representativeness, duplicates, leakage, contamination and personal data handling. Document whether model training exposure is unknown.
- Baselines: relevant, reasonably optimized, comparable, reproducible. Match model, task and resource conditions where possible; explain differences and avoid deliberately weak baselines.
- Ablation: isolate components, control additional resource consumption and evaluate alternatives.
- Metrics: objective correctness, task success, retrieval precision/recall, hallucination frequency with defined rubric, agent/tool reliability, latency, throughput, peak host/device memory, power/energy and cost. Use only applicable metrics; define collection procedure and measurement boundaries.
- AI judges: calibrate against deterministic tests or human assessments where practical; document judge configuration, bias and uncertainty. Never assume model agreement establishes ground truth.

## 5. Evidence levels (internal, not certification)

| Level | Meaning |
|---|---|
| E0 | Speculation or untested possibility |
| E1 | Defined testable hypothesis |
| E2 | Preliminary observations or experimental evidence |
| E3 | Controlled internal validation |
| E4 | Documented internal reproduction |
| E5 | Independent reproduction or replication, with external evidence |

Levels describe evidence provenance and stage, not guaranteed truth or a numeric probability. Record contradictory evidence, uncertainty and quality separately. Peer review is a separate attribute. An inconclusive controlled experiment is still an experiment, not evidence supporting the hypothesis.

## 6. Research maturity (internal management framework)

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
| RML-8 | Independent reproduction/replication achieved |

Do not advance maturity solely because a document or agent-generated plan exists. Maturity is not scientific correctness.

## 7. Reproducibility and artifacts

Maintain proposal, review, protocol, source code, environment lock/configuration, model/data manifests, raw outputs, derived results, analysis scripts, report and reproduction instructions. Record exact Git commit and artifact checksums where practical. Preserve originals outside Git when large or restricted; maintain manifests and access conditions. Regenerate tables/figures from scripts. Distinguish repeatability under the same setup from independent replication; disclose restrictions and missing artifacts.

## 8. AI-assisted research and the 4D framework

AI may support discovery, hypotheses, design, implementation, statistics, critique, reporting and reproducibility checks. AI-generated content is not self-validating evidence. Human researcher is accountable.

- **Delegation:** decide what to assign based on capability, consequence, access, human expertise and verification needs.
- **Description:** provide research objective, context, constraints, sources, protocol, output and acceptance criteria.
- **Discernment:** verify sources at origin, code/tests, mathematics, data integrity, bias, interpretation and alternatives.
- **Diligence:** document AI involvement, ensure privacy and ethical conduct, and approve final claims.

Agents must log assigned objectives, instructions, model/tool versions, external sources, experiments, files changed, errors, resources and review decisions. Set explicit permissions and budget limits. Require human approval for publication, external actions and material protocol changes. No silent edits to raw evidence or confirmatory criteria. Use versioned records and structured retrieval instead of trusting conversational memory. Disclose material AI tasks, models/tools and human verification in reports. AI must not be an accountable author.

## 9. Governance and safety

Identify responsible researcher, project ID, classification, maturity, objectives, funding, conflicts and approval requirements. Verify employment/IP obligations before releasing work. No employer resources or proprietary data without authorization. Human subjects, biological/medical data and sensitive personal information require separate ethics, privacy and regulatory assessment. Protect credentials and restricted material; use data minimization.

## 10. Documentation and versioning

Use `NERTO-RP-001` for projects, `NERTO-RP-001-EXP-001` for experiments, `NERTO-TR-2026-001` for reports and `NERTO-DS-001` for datasets. Logs record date, researcher, objective, sources, observations, decisions, failures, open questions and next steps. Git tracks reviewed changes; do not commit secrets or large model weights. Correct records transparently.

## 11. Publication and continuous improvement

Reports include abstract, introduction, related work, question/hypotheses, methods, results, discussion, limitations, conclusion, references, artifacts, funding/conflicts and AI disclosure. Label working notes, proposals, preliminary results, technical reports, preprints and peer-reviewed work accurately. Select licenses after checking third-party rights. Preserve useful negative results. Version methodology changes and explain them; never retroactively conceal deviations.

## 12. External reference starting points

- [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Center for Open Science](https://www.cos.io/)
- [Open Science Framework](https://osf.io/)

These are reference starting points, not certifications, affiliations or claims of compliance. See [reference plan](references/README.md) for source validation.
