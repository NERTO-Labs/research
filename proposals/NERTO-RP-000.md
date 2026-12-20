# NERTO-RP-000 — Foundations of sovereign intelligence systems

Status: draft proposal; evidence E0 (project level: the proposed infrastructure is untested and no hypothesis below has prespecified margins); maturity RML-0 (idea; approving this proposal does not change maturity). Classification: experimental engineering (research infrastructure). Responsible researcher: to be confirmed. Formal registration pending researcher approval. No funding, results or completed infrastructure claimed. Version 0.1.0, 2026-12-20.

| Field | Value |
|---|---|
| Project ID | NERTO-RP-000 |
| Title | Foundations of Sovereign Intelligence Systems |
| Short name | Sovereign Intelligence Foundation (a project short name, not an organization or legal entity) |
| Status | Draft proposal; formal registration pending researcher approval |
| Classification | Experimental engineering ([methodology §1](../METHODOLOGY.md#1-purpose-and-classifications)); scope: research infrastructure |
| Program | AI-SYS (proposed); intended to support AI-SYS, AGI-ORCH and COG-ARCH (no NEURO component) |
| Evidence | E0 at project level. Claim level: E0 for untested capabilities; a hypothesis below would move to E1 once it states concrete candidate margins (this project's reading of the evidence levels, matching NERTO-RP-001) ([evidence levels](../METHODOLOGY.md#5-evidence-levels)) |
| Maturity | RML-0. RML-1 requires a recorded problem definition and literature review ([maturity levels](../METHODOLOGY.md#6-research-maturity-levels)) |
| Priority | Proposed P0 (the AI-SYS program is P0 in the [research agenda](../RESEARCH_AGENDA.md#programs)) |
| Responsible researcher | To be confirmed |
| Funding | None claimed |
| Publication status | Proposal (public draft in this repository); no report released; not peer reviewed |

## Motivation and observation

Access to artificial intelligence does not by itself give anyone sovereignty over intelligence. People can still depend on centralized computing infrastructure, proprietary interfaces, external data processing, model weights they cannot inspect, or services outside their control.

NERTO Labs' [purpose](../README.md#purpose) is to advance humanity through intelligence. Its [research mission](../README.md#research-mission) includes preserving individual sovereignty over intelligence. Principle 17 of the [research principles](../PRINCIPLES.md) reads:

> The advancement and integration of biological and artificial intelligence should strengthen individual autonomy rather than diminish it. Individuals should retain meaningful control over their intelligence, cognitive data, augmentation technologies and the systems upon which their cognitive capabilities depend.

RP-000 proposes an operational reading of that principle for research infrastructure. In a sovereign research environment, the individual keeps meaningful control over eight things:

- their computational resources;
- their AI systems;
- their models and model adaptations;
- their research data;
- their experimental objectives;
- their systems' operational permissions;
- their intellectual property;
- their participation in external intelligence services.

The first three items are concrete cases of "the systems upon which their cognitive capabilities depend". Research data is not "cognitive data" in the principle's sense, and no neural, biological or personal cognitive data is collected. Research data and the last four items are additions this project proposes; they are not in the principle's text. Local execution is one way to support sovereignty. It does not define or guarantee it. This reading serves the agenda's [unifying research question](../RESEARCH_AGENDA.md#unifying-research-question).

Objective: establish the scientific, computational, security and governance foundations needed to investigate sovereign intelligence systems, starting on resource-constrained personal computers. The foundation would support later research into:

- hardware-efficient AI;
- local and private intelligence;
- autonomous learning;
- multi-model orchestration;
- cognitive architectures;
- human–AI integration;
- intelligence sovereignty;
- secure, reproducible experimentation.

Every capability in this document is proposed. None is claimed as built, tested or validated.

Project principle (proposed for this project; not an amendment to the research principles): NERTO Labs shall not pursue AI improvement without the ability to independently measure, understand, constrain and govern that improvement. Intelligence advancement must remain compatible with individual sovereignty, scientific integrity, reproducibility and meaningful human control. The objective is to establish scientific and technological foundations through which humanity can responsibly advance its intelligence.

Uncertainty: nobody knows yet whether the available equipment can support this work. Nothing in the [infrastructure inventory](../infrastructure/INFRASTRUCTURE.md) has been independently verified.

## Literature and gap

No literature review has been carried out for RP-000, and no research gap or novelty is claimed. The review would cover these topics:

- self-training and synthetic data;
- self-play;
- curriculum learning and automated curricula;
- rejection sampling;
- verifier-guided learning;
- test-time compute;
- parameter-efficient fine-tuning (PEFT), including low-rank adaptation (LoRA);
- quantized training;
- continual learning and forgetting;
- adaptive evaluation and benchmark contamination;
- reward hacking and model collapse;
- agentic learning;
- local inference and efficiency;
- execution isolation;
- intelligence sovereignty.

Each source is recorded with the [literature review template](../templates/literature-review.md), plus its reproduction status. Primary papers, official documentation and reproducible artifacts come first. AI-generated summaries are not independent evidence.

The researcher's private adaptive-learning plan cites references that have not been checked. Each must be verified at its primary source before use. Starting points already listed in the [reference discovery plan](../references/README.md) apply where relevant.

## Research question and scope

Primary question: how can a secure, resource-constrained and individually controlled computational environment support reproducible AI experimentation, adaptation and evaluation?

Secondary questions:

1. What computational capabilities can be established on consumer-grade hardware? Answers will describe the project's measured development machine. Whether they transfer to other consumer hardware is a separate question.
2. What execution architectures provide practical isolation for AI-generated workloads?
3. How can multiple local models operate within limited memory and computational budgets? RP-000 builds the supporting infrastructure; the controlled comparison belongs to [NERTO-RP-001](NERTO-RP-001.md).
4. How can AI-generated solutions be evaluated independently of model judgment?
5. Can parameter-efficient adaptation produce reproducible improvements on previously unseen tasks?
6. What limitations prevent reliable iterative learning under constrained computational resources?
7. How can human authority be preserved throughout increasingly automated research workflows?

These questions are at the problem-definition stage. Before RML-2, each must be narrowed to a named system, variables and constraints ([research lifecycle](../METHODOLOGY.md#2-research-lifecycle)). Building infrastructure answers engineering questions, which is not a scientific finding in itself.

In scope:

- the eight workstreams below;
- exploratory characterization;
- confirmatory tests of the hypotheses, but only under approved protocols and only when the agenda's limit of one active confirmatory project allows it.

Out of scope:

- Human-subject research, and any neural, biological or medical data. RP-000 involves no human participants (see the research principles' [governance](../PRINCIPLES.md#governance) section).
- Frontier-scale training, and any claim of frontier parity.
- Changes to NERTO-RP-001's inference-only scope. No training variables enter RP-001's confirmatory experiments without an approved, dated protocol amendment.
- Hosted models, paid APIs, cloud compute and external training, unless approved for a specific use. By default every model studied or run in an RP-000 experiment runs locally. AI assistants used for drafting, coding or review fall under [methodology §8](../METHODOLOGY.md#8-ai-assisted-research-and-the-4d-framework) and are disclosed under Review; the diagnostic-information and data-classification rules below still apply to anything shared with them. Any external service used in an experiment needs four things:
  - the responsible researcher's approval for that use;
  - a data-classification check;
  - a check of its terms on training with its outputs;
  - disclosure in the run record.

Claims this project will not make without scoped supporting evidence:

- artificial general intelligence;
- recursive self-improvement;
- unrestricted autonomy;
- frontier parity;
- general intelligence amplification;
- proven sovereignty;
- universal security;
- an established compute advantage;
- novelty;
- independent replication;
- peer-reviewed validation.

Results describe observed capabilities under documented conditions.

### Relationship to other projects

| Project | Scope | Relationship to RP-000 |
|---|---|---|
| NERTO-RP-000 | Foundations of sovereign intelligence systems | Proposes shared research infrastructure and controls |
| [NERTO-RP-001](NERTO-RP-001.md) | Hardware-efficient sovereign AI systems. Inference only; tests whether a demand-loading policy reduces peak memory within accuracy and latency margins | Proceeds under the approved roadmap without waiting for RP-000; could use RP-000's diagnostic procedures and record conventions where they are ready. Its baseline harness would be built once, under RP-001, and RP-000 would later reuse and extend it |
| [NERTO-RP-002](NERTO-RP-002.md) | Human-inspired memory architectures for LLMs. Structured indexing for long-context retrieval under a fixed token budget | Would start after RP-001's baseline pipeline is reliable, or earlier only if its scope and resources are approved; could reuse RP-000's evaluation and reproducibility records |
| Future project, identifier pending | Autonomous learning systems: iterative model adaptation | Could take over confirmatory work on the hypotheses H-000-02 to H-000-05 if registered |
| Later RP-001 phase or separate AGI-ORCH proposal (to be decided) | Agent orchestration under resource constraints | Would build on the WP-05 orchestration infrastructure |

No identifier is assigned to future work until the researcher approves it.

## Hypotheses (prospective)

All five hypotheses are prospective and untested; none is a result. Their labels are local to this proposal. They are not research record IDs in the sense of [documentation and versioning](../METHODOLOGY.md#10-documentation-and-versioning), and any new identifier convention needs researcher approval.

| Label | Hypothesis (prospective) | Null or failure condition |
|---|---|---|
| H-000-01 | Local models can meet predefined memory, latency and reliability requirements on the development machine. | A required constraint cannot be met. |
| H-000-02 | Verified iterative synthetic training improves performance on unseen tasks compared with the unchanged model under comparable inference conditions. | No practically meaningful improvement. |
| H-000-03 | Secondary model checking reduces invalid or ambiguous generated tasks compared with no checking. | No practically meaningful reduction. |
| H-000-04 | Bounded retries with verification improve task success under comparable compute budgets. | No practically meaningful improvement. |
| H-000-05 | Parameter-efficient adaptation improves performance on a narrow task distribution, compared with the unchanged base model, within resource and regression limits. | Insufficient improvement, or a limit is exceeded. |

"Verified" has the meaning defined in WP-04: the output passed the trusted deterministic evaluator.

Before any confirmatory test, an experiment protocol must define the following, and it must be approved and committed before the data are collected:

- the task population;
- variables;
- effect thresholds;
- baselines;
- the sample-size rationale;
- the uncertainty method;
- failure criteria;
- a frozen analysis plan.

The protocol uses the [experiment template](../templates/experiment.md) and an ID in the form NERTO-RP-NNN-EXP-NNN. That is also where "practically meaningful" is finally fixed, as a prospective margin. A hypothesis would move to claim-level E1 once it states concrete candidate margins, as NERTO-RP-001's H1 does; until then it stays at E0, and so does the project label.

H-000-01 is a feasibility requirement for the infrastructure; comparing memory-management policies belongs to NERTO-RP-001. Confirmatory work on the hypotheses H-000-02 to H-000-05 may move to the future autonomous-learning proposal once one is registered. Passing engineering acceptance tests is not scientific validation.

## Design

RP-000 is organized into eight workstreams. Each would produce infrastructure, procedures or records, and none has started. The labels WP-01 to WP-08 are local to this proposal.

### WP-01 — Hardware and computational foundations

Objective: establish the verified capabilities and limits of the research environment.

Scope:

- CPU and GPU architecture;
- usable GPU memory and system memory;
- storage capacity and performance;
- operating system configuration and virtualization support;
- GPU drivers and runtimes;
- memory bandwidth and power draw, where measurable;
- thermal limits;
- stability under sustained load;
- resource contention.

Deliverables:

- a verified, sanitized summary in the [infrastructure inventory](../infrastructure/INFRASTRUCTURE.md);
- a capability report, kept internal unless released through the [report template](../templates/research-report.md);
- a register of resource limits;
- reproducible, read-only diagnostic procedures.

Raw diagnostic output stays local. Only reviewed summaries are published, without device identifiers or other unnecessary identifying information.

### WP-02 — Security, privacy and execution isolation

Objective: establish controlled environments for running research workloads and AI-generated code.

Scope:

- operating system security;
- Secure Boot, TPM-backed security and disk encryption;
- hardware virtualization;
- container, virtual machine and microVM isolation;
- filesystem permissions and network isolation;
- resource limits;
- dependency integrity and model supply-chain security;
- research data classification;
- credential management;
- recovery and rollback.

Containers are one isolation mechanism, not an absolute security boundary. Docker, virtual machines and microVMs are candidates. Each is evaluated against its actual threat model and verified compatibility.

The development machine is reported, but not verified, to run Linux under WSL2. Two questions must therefore be answered before WP-02 relies on these features:

- Are Secure Boot, TPM and disk encryption properties of the Windows host or of the Linux environment?
- Is nested virtualization available for microVMs?

Only the development laptop is in scope. The archive node and network devices stay out of scope unless the researcher approves otherwise. Work is limited to read-only inspection unless the researcher authorizes a specific change after a tested backup and restore.

Deliverables, all proposed drafts for researcher approval rather than policies in force:

- a threat model;
- a security architecture;
- an execution isolation policy;
- a data classification policy;
- a diagnostic-information handling policy;
- security validation procedures;
- incident recovery procedures.

Detailed threat models and security configurations stay private. Only reviewed, sanitized summaries are published.

### WP-03 — Local intelligence infrastructure

Objective: establish reproducible local inference with appropriately licensed models.

Scope:

- open-weight dense and mixture-of-experts language models;
- quantization;
- CPU/GPU offloading;
- memory-mapped loading;
- KV-cache management;
- context-length limits;
- local inference servers;
- model loading and unloading;
- latency and token throughput;
- compatibility;
- model provenance and integrity.

Candidate technologies:

- llama.cpp;
- GGUF model files;
- CUDA-compatible runtimes;
- Python;
- isolated dependency environments;
- local inference APIs.

Candidate model families: Qwen, gpt-oss and Gemma, among other open-weight models. These are candidates only. Before selection, each model's exact version, license and hardware compatibility are verified at the primary source, and the license check covers fine-tuning, derivatives and use of outputs. The results go in the [model manifest](../infrastructure/MODEL_MANIFEST.md). No model is described as the best available without a defined comparison method and supporting evidence.

### WP-04 — Evaluation and verification infrastructure

Objective: establish reliable ways to measure AI performance.

Scope:

- deterministic task evaluators and unit-test-based evaluation;
- reference implementations;
- benchmark datasets and their provenance;
- test-quality assessment;
- baseline measurement;
- statistical analysis;
- regression testing;
- contamination controls;
- reproducible run manifests;
- failure classification;
- result tracking.

Outcomes that can be checked independently are preferred to model judgment. Agreement between models is not ground truth ([computational AI standards](../METHODOLOGY.md#4-computational-ai-standards)).

In this proposal, a solution counts as "verified" only when it passes a versioned deterministic evaluator: unit tests, a reference implementation or an exact-match check. The quality of that evaluator must have been assessed, for example with a human-audited sample and a measured false-pass rate.

The first baseline harness would be built once, under NERTO-RP-001, as the approved [roadmap](../ROADMAP.md) schedules for Days 15–30. WP-04 would then reuse and extend it without changing RP-001's configuration once that is frozen.

### WP-05 — Multi-model orchestration

Objective: establish controlled coordination between specialized local models.

Scope:

- sequential model execution;
- model specialization;
- resource-aware scheduling mechanisms;
- dynamic loading;
- task routing;
- secondary model checking;
- failure recovery and handoffs;
- resource contention and computational overhead;
- permission boundaries.

Secondary model checking is advisory. A model-based check never counts as verification on its own. Any model judge used for decisions is calibrated against deterministic tests or human assessment, and documented.

WP-05 builds mechanisms and logging. Whether resource-aware scheduling can reduce peak memory without unacceptable quality or latency loss is the AI-SYS program question in the research agenda, which NERTO-RP-001 tests; RP-000 does not test it.

### WP-06 — Controlled adaptive intelligence

Objective: build a bounded experimental environment for iterative model adaptation. This environment is proposed, not an existing capability. Successful self-training is not required for the foundation milestone.

Scope:

- synthetic task generation;
- checked training tasks and collection of verified solutions;
- parameter-efficient fine-tuning and LoRA;
- training-data selection;
- curriculum generation;
- candidate model evaluation;
- versioning and regression detection;
- controlled retention and rejection;
- rollback;
- learning saturation;
- the computational efficiency of adaptation.

Terms used in this proposal:

- Iterative self-training: repeated cycles in which a model's own verified solutions to generated tasks become training data for a candidate version of that model.
- Verified synthetic experience: generated tasks and solutions that passed the trusted deterministic evaluator (see WP-04).
- Bounded autonomous learning: a training loop that runs without step-by-step human input, but only inside an approved protocol's budgets, permissions and stopping conditions.
- Controlled model adaptation and gated model improvement: a candidate version is kept only if it passes the protocol's prespecified gate. Keeping it shows that it passed the gate under the gate's measured scope. It is not evidence of general improvement.

RP-000 does not claim unrestricted recursive self-improvement, and will not describe this work that way.

### WP-07 — Scientific reproducibility

Objective: make research activity produce durable, auditable and reproducible records.

WP-07 puts into practice the records the [methodology](../METHODOLOGY.md#7-reproducibility-and-artifacts) already requires:

- experiment IDs;
- research logs;
- model and data manifests;
- environment lock files or configuration;
- version-controlled protocols;
- configuration checksums;
- preserved raw results;
- analysis scripts;
- reproduction instructions;
- negative-result records;
- protocol deviation records.

Some formats do not exist yet, such as run IDs, environment manifests and model-version identifiers. These would be proposed as a dated methodology amendment rather than invented here. Exact environment records such as lock files and version strings would live with the code or in private storage, referenced here by commit or checksum.

### WP-08 — Human governance and intelligence sovereignty

Objective: keep meaningful human authority over research systems.

These are already repository policy:

- delegation;
- resource authorization;
- execution permissions;
- publication approval;
- limits on external communication;
- accountability;
- IP checks;
- AI disclosure.

They are set out in the [agent instructions](../AGENTS.md#operating-rules), [methodology §8](../METHODOLOGY.md#8-ai-assisted-research-and-the-4d-framework) and the [publication checklist](../governance/PUBLICATION_CHECKLIST.md). WP-08 implements and tests technical controls for those policies. It also proposes controls that existing policy does not yet specify for automated runs:

- human intervention points;
- emergency stops;
- rollback procedures;
- a log of every authorization.

Experimental automation never overrides the responsible researcher. Automated WP-05 and WP-06 runs do not start until a responsible researcher is named.

### Controlled adaptive intelligence architecture (candidate design)

The researcher holds a private adaptive-learning build plan. RP-000 treats it as a candidate engineering design, not a validated research protocol. The complete plan stays private until it has had technical, rights and publication review. According to the researcher's instructions, the plan reports simulated pipeline testing, not execution on real hardware; that report has not been checked. Nothing below has been implemented.

```mermaid
flowchart TD
 H[Human researcher] --> P[Approved protocol]
 P --> G[Task generator] --> C[Independent checker] --> T[Approved tasks] --> S[Solution generator] --> V[Trusted deterministic evaluator] --> D[Verified dataset] --> L[Controlled fine-tuning] --> M[Candidate model] --> E[Protected evaluation gate] --> R[Retain or reject] --> A[Experimental model]
 A --> G
 A --> F[Protected final evaluation]
 P --> E
 P --> F
 V --> LOG[Research records]
 E --> LOG
 R --> LOG
 F --> LOG
 H --> LOG
```

Roles in the candidate design:

- The primary model generates tasks and solutions.
- A secondary model (the "independent checker" in the diagram) screens tasks for ambiguity and validity. It is advisory: only the trusted evaluator decides correctness. Different model families are preferred where practical, but their errors can still be correlated.
- A trusted deterministic evaluator tests correctness.
- Training produces candidate adaptations.
- An evaluation controller compares candidates with baselines on protected splits.
- A research controller enforces permissions and budgets.
- The human researcher approves protocols and every external action.

Models in the loop must not:

- modify evaluators, protected datasets, final answers, promotion criteria (set prospectively in the protocol), records, security controls, permissions or budgets;
- access unrelated files or credentials;
- communicate externally, purchase resources, publish, commit or push without per-action human authorization (approving a protocol does not count, and the agent instructions allow no automatic commit or push);
- disable intervention.

Any configuration change a model proposes is validated against a bounded schema before use.

Lifecycle of one experiment:

1. Register the original model.
2. Establish a baseline.
3. Generate and assess tasks.
4. Generate and evaluate solutions.
5. Version the training data.
6. Train within limits.
7. Evaluate the candidate and check for regressions.
8. Keep or reject it.
9. Preserve lineage and results.
10. Apply the stopping rules.

Keeping and promoting candidates: within an approved protocol and its budget, the protected evaluation gate keeps or rejects candidates automatically. The responsible researcher approves each protocol, including its gate criteria, and can halt the loop at any time. Every keep, reject and rollback decision is logged. A kept model can't be used outside its experiment without the researcher's explicit approval, whether in another project, a frozen protocol or a release. Keeping a model within an experiment does not approve it for production or publication.

### Experimental methodology

Exploration may assess compatibility, memory use, inference, training, benchmark difficulty, evaluator reliability, isolation, configurations and confounds. Exploration is never presented as confirmation.

Confirmatory work requires an approved, timestamped protocol ([experimental protocol](../METHODOLOGY.md#3-experimental-protocol)) that includes:

- frozen datasets;
- baselines;
- controlled variables;
- a sample-size rationale;
- randomization or counterbalancing, where appropriate;
- a seed policy;
- prespecified metrics and analysis;
- budgets;
- stopping criteria;
- deviation records.

Candidate comparison conditions (the labels are local to RP-000 and unrelated to RP-001's B1, B2, T1 and T2):

| Condition | Description |
|---|---|
| B0 | Original, unchanged model |
| B1 | Original model with bounded inference retries |
| B2 | Adaptation on fixed human-authored data |
| B3 | Adaptation on verified synthetic data |
| B4 | Iterative adaptation without secondary checking |
| T1 | Iterative adaptation with secondary checking |

Each protocol selects the comparisons relevant to its hypothesis, and matches what can be matched:

- compute and token budgets between retries and adaptation;
- data volume between B2 and B3;
- iteration counts;
- model family.

Ablations may cover task generation, checking, verification, data selection, curriculum, fine-tuning, retries, prompts, hyperparameters and orchestration. Causal claims require a design that supports them.

Dataset splits:

| Split | Purpose | Training permitted |
|---|---|---|
| Smoke | Pipeline functionality | Not used for scientific evaluation |
| Training | Adaptation | Yes |
| Development | Configuration selection | No direct training |
| Gate | Candidate comparison | No |
| Regression | Detecting capability loss | No |
| Final | Confirmatory evaluation | No |

For every dataset, record:

- origin and license;
- IDs and versions;
- checksums;
- duplicates and semantic overlap;
- contamination risks;
- inclusion and exclusion criteria;
- access restrictions.

Registered datasets use IDs in the form NERTO-DS-NNN. Generated tests are kept separate from trusted tests. Generated training tasks are checked for overlap with the gate, regression and final splits. Public benchmarks may already be in a model's pretraining data.

These risks are tracked and reported:

- repeated testing against the gate split;
- multiple comparisons;
- adaptive overfitting;
- selection bias;
- lineage;
- cumulative regression.

The final split stays independent of configuration and promotion decisions and is never used for tuning.

Measurements (each protocol defines how every metric is collected and what it covers, as the [computational AI standards](../METHODOLOGY.md#4-computational-ai-standards) require):

- Task performance:
  - success and correctness;
  - hidden-test pass rate;
  - first-attempt and bounded-retry success;
  - generalization to unseen tasks;
  - regressions;
  - invalid generated tasks;
  - evaluator false positives and false negatives.
- Compute:
  - peak RAM and VRAM;
  - load time and time to first token;
  - throughput and latency;
  - training duration and throughput;
  - generated and processed tokens;
  - storage;
  - failures and out-of-memory events;
  - energy and thermal behavior, where measurable.
- Adaptation:
  - change relative to the original model and to the currently kept model;
  - change per training example and per unit of compute;
  - regressions;
  - data quality;
  - rejection rate;
  - saturation;
  - variability across independent runs.
- Statistics:
  - sample sizes;
  - absolute and relative effects;
  - uncertainty intervals;
  - task and run variability;
  - failures and exclusions;
  - assumptions;
  - sensitivity analyses;
  - practical significance.

Training and inference costs are reported separately. Token counts alone do not measure compute efficiency.

## Resources and risk

Hardware: the [infrastructure inventory](../infrastructure/INFRASTRUCTURE.md) records equipment the researcher reported, which has not been independently verified. RP-000 assumes no capability until WP-01 measures it.

Diagnostic information: collect it locally, minimize it before any external transmission, and disclose only what an authorized research objective needs. Public documents produced by RP-000, including its summaries in the infrastructure inventory and the model manifest, must not contain any of the following. This goes beyond the repository's [never-commit list](../CONTRIBUTING.md#what-must-never-be-committed).

- computer names, usernames, serial numbers or service tags;
- hardware UUIDs, or TPM or disk identifiers;
- MAC or private IP addresses, or home network identifiers;
- recovery keys, credentials, API keys, tokens or SSH private keys;
- personal paths;
- sensitive raw logs;
- employer information;
- unpublished IP.

Exceptions need a justification and the researcher's approval. Secrets never belong in the public repository. The documentation check cannot detect most of these items, so each change is reviewed by hand.

Untrusted code: code generated by models in RP-000 experiments (generator, solver and orchestrated models alike) is untrusted. It runs only in an isolated environment with:

- no network access by default;
- no access to credentials, SSH keys, the archive node, the host filesystem or local-only research material;
- least privilege;
- CPU, memory, process and time limits;
- controlled input and output;
- evaluation by the trusted evaluator, outside that environment;
- failure logging.

The evaluator and protected data are kept apart from untrusted execution. Unattended runs start only after the WP-02 validation procedure has passed.

Dependencies are installed from official sources after checking versions, licenses, checksums where available, installation permissions, network requirements and supply-chain risks. Unnecessary remote code execution is avoided.

Environment freeze: RP-000 shares hardware with NERTO-RP-001. From the point RP-001 pins its run environment until its confirmatory runs end (planned Days 15–70), the RP-001 machine gets no host security, driver, runtime or virtualization changes beyond RP-001's own recorded setup, and runs no concurrent training. Any other change, including a security update that should not wait, is applied only with the researcher's approval and recorded as a dated, justified RP-001 deviation. An environment manifest is captured before and after any such change.

Public and private records: the public repository is the canonical reviewed record.

- Principles, approved methods and reviewed proposals are published.
- Hardware details, code, datasets and results are sanitized and reviewed before release.
- Identifiers, raw sensitive logs, unreviewed plans and unpublished IP stay private.
- Credentials stay in dedicated secure storage.
- Local-only material is described generically in public documents and never linked.
- Private stores are not synchronized automatically.

A private command knowledge base would record each research command:

- the exact command or a sanitized equivalent;
- its purpose, shell and operating system;
- prerequisites and permissions;
- an explanation of its arguments;
- expected output and how to interpret it;
- side effects and risks;
- sensitive fields;
- its official source and verification date.

Each command is classified as read-only, configuration-changing, installing, network-accessing, privileged or destructive. Documenting a command does not authorize running it.

AI-assisted research: the 4D framework in [methodology §8](../METHODOLOGY.md#8-ai-assisted-research-and-the-4d-framework) applies as written. For RP-000:

- Discernment includes a security review of generated code and a search for competing explanations.
- Diligence includes provenance, IP and stated limitations.

AI is not an accountable author, nor an independent authority on its own claims.

Resource governance: every experiment protocol sets limits on:

- duration and training steps;
- rounds and generated tasks;
- downloads and disk use;
- expenditure;
- thermal conditions;
- external-service permissions.

It also defines how a human intervenes. Cloud compute, paid APIs and external training need separate approval. No funding is assumed.

Stopping and failure conditions: a run stops on any of these:

- the researcher's request;
- budget exhaustion;
- isolation failure;
- unauthorized network access;
- exposure of protected data;
- missing provenance;
- compromised evaluation;
- a hardware limit violation;
- predefined repeated failures;
- a permission violation;
- achievement of its objective;
- loss of scientific justification.

Partial and failed results are preserved. A stopped run is not restarted without an approved policy.

Licensing and rights:

- Model and dataset licenses are checked at their primary source before use, including whether they allow fine-tuning, creating and distributing derivatives, and training on model outputs.
- Model weights of any size are never committed to Git, and that includes adapters, checkpoints and optimizer states.
- RP-000 plans no release of adapters or fine-tuned weights. Any release would need a license check, the researcher's approval and the publication checklist.
- Training data excludes personal, private, employer and restricted material.
- The repository itself has no license yet ([status and licensing](../README.md#status-and-licensing)).

Ethics and conflicts: no human participants or biological data are involved. Employment and IP obligations are checked before any release ([governance and safety](../METHODOLOGY.md#9-governance-and-safety)).

Main risks and mitigations:

- Correlated errors between generator, checker and evaluator: deterministic evaluation, assessed test quality, and different model families where practical.
- Reward hacking or evaluator gaming: protected evaluators and datasets that models cannot modify, plus audited samples.
- Contamination and adaptive overfitting: separate splits, overlap checks, and a final split independent of configuration and promotion.
- Isolation failure or data exposure: the untrusted-code rules and stopping conditions above.
- Hardware limits and thermal stress: measured limits, budgets and stopping conditions.
- Confounding RP-001: the environment freeze, and no training variables in RP-001.
- Scope growth on a single researcher's time: phase exit criteria and the approved roadmap.

Not yet verified:

- the availability and compatibility of candidate models;
- inference performance;
- whether GPU training is feasible here, and how long it would take;
- Docker or other isolation on this machine;
- how well adaptation works;
- promotion statistics;
- generalization;
- cumulative regression;
- novelty;
- the private plan's external references.

## Deliverables and schedule

Development phases. Exit criteria are engineering checks; passing one does not raise maturity by itself.

| Phase | Work | Exit criteria |
|---|---|---|
| 0 | Hardware, security, environment, data classification, diagnostics, budgets | Capabilities and constraints reviewed |
| 1 | Pinned small model, runtime, environment, baseline | Stable, repeated local inference measurements |
| 2 | Evaluators, benchmarks, reference solutions, isolation, analysis | Validation tests pass and known failures are handled |
| 3 | Sequential models, model lifecycle, scheduling, checking | Coordination stays within resource and security limits |
| 4 | Verified data, fine-tuning, versioning, rollback | Reproducible training artifacts, whether or not performance improves |
| 5 | Bounded iterative learning with keep-or-reject decisions | Approved cycles complete without boundary violations |
| 6 | Frozen comparisons, held-out evaluation, regression checks, repeats, ablations | Findings documented with uncertainty and evidence levels |
| 7 | Report, reproduction, reviewed code, results and manifests, AI disclosure | Human approval and a completed publication checklist |

Negative and inconclusive results are acceptable outcomes.

Initial foundation milestone:

- hardware verified;
- diagnostics protected;
- reproducible local inference;
- one model registered with verified provenance;
- deterministic evaluation operating;
- isolation assessed;
- resources measured;
- records retained;
- intervention and stopping mechanisms in place;
- governance reviewed.

Successful self-training is not required.

Possible later documents are listed below. They are optional and not created by this proposal; each would point to existing policies rather than repeat them.

- Under infrastructure/:
  - SECURITY_ARCHITECTURE.md;
  - EXECUTION_POLICY.md;
  - ENVIRONMENT_MANIFEST.md;
  - DATA_MANIFEST.md;
  - EVALUATION_ARCHITECTURE.md;
  - ADAPTIVE_LEARNING.md.
- Under governance/: DATA_CLASSIFICATION.md.

Schedule: this proposal sets no dates. The approved 90-day roadmap stays as it is. Its [proposed RP-000 section](../ROADMAP.md#proposed-integrating-nerto-rp-000-not-approved) describes how phases 0 to 2 overlap work already scheduled for NERTO-RP-001; isolation setup that changes the shared machine waits for the end of RP-001's confirmatory runs or is recorded as an RP-001 deviation. Later phases are unscheduled: they would start after Day 90, or earlier only by an approved roadmap amendment, and in either case only once the researcher approves their start. Only one confirmatory project may be active until a repeatable benchmark pipeline exists ([research agenda](../RESEARCH_AGENDA.md#programs)), and RP-000 does not take that slot from RP-001.

## Review

Approval status: nothing below has been approved. Each item needs the responsible researcher's decision:

- formal registration of RP-000;
- roadmap changes;
- new identifiers, including the hypothesis labels above;
- methodology amendments;
- confirmatory thresholds, which are set prospectively;
- unattended execution;
- system-level installations;
- host security changes;
- external compute;
- transmission of private data;
- publication;
- commits and pushes.

Protocol: none yet.

Completing or approving this documentation does not by itself raise the evidence or maturity labels and is not research completion ([maturity levels](../METHODOLOGY.md#6-research-maturity-levels)).

Changes: version 0.1.0 (2026-12-20) is the first draft. It was prepared from the researcher's documentation instructions of 2026-12-19, which are kept private.

AI assistance: Claude Code (Claude Opus 5.5) drafted this proposal and the related documentation changes from the researcher's instructions and decisions. It checked them against repository policy with the documentation check and with reviews run by the same tool and model, which are not independent review. No human has reviewed it yet; the pull request will record the human verification once it has happened.

Unresolved questions:

- Who is the responsible researcher?
- Should RP-000 stay under AI-SYS, or should its program assignment change at the next agenda review?
- What margins make each hypothesis testable?
- Against which comparator is H-000-04 tested: single attempts (B0) or adaptation (B2 or B3)?
- Is agent orchestration a later NERTO-RP-001 phase or a separate proposal?
- Which future proposal, if any, takes over the learning hypotheses?
- Should the project principle and the diagnostic do-not-publish list be proposed as amendments to the research principles and the contribution rules?
