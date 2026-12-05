# NERTO-RP-001 — Hardware-efficient sovereign AI systems

Status: draft proposal; evidence E1 (proposed hypothesis); maturity RML-0 until literature review and question approval. Classification: applied research / experimental engineering. Responsible researcher: to be confirmed. No funding or completed trials claimed.

## Motivation and question

Open-weight availability does not guarantee affordable execution. Model weights, activations, KV cache, runtime overhead and concurrent workloads compete for host and device memory. Investigate whether a resource-aware local execution policy can reduce peak memory while retaining useful task performance under a single-user workload.

## Scope

Inference only, on existing open-weight models with compatible licenses. Start with small text models, sequential requests and two model roles. Add concurrency, quantization or CPU/GPU offload as separate experiments after baseline stability. No frontier training or claim of frontier parity. Privacy here means the tested inference and task data remain local; downloads and updates may require external access.

## Hypotheses (prospective)

H1: Compared with an optimized always-resident two-model baseline using the same models, task mix and hardware, a demand-loaded policy reduces peak memory of the constrained resource by at least 30%, with a task accuracy decrease of no more than 5 percentage points and median end-to-end latency no greater than twice baseline. These are candidate engineering thresholds, not validated results; revise before confirmation based on exploratory runs, practical needs and feasibility. Freeze thresholds in the confirmatory protocol before confirmatory data are collected; any later amendment must be dated and justified.

H0: At least one of the prespecified requirements is not met. Define the constrained resource (host RAM or GPU VRAM) before confirmation; report both separately. Use uncertainty intervals to assess whether all margins are supported rather than treating a noisy point estimate as proof.

## Design

- B1: same two models preloaded when feasible, with fixed task routing and tuned inference settings.
- B2: single generalist model under the same hardware budget (secondary system-level comparison, not a causal test of residency alone).
- T1: same models and routing as B1; demand loading/unloading with explicit memory policy. Count load and unload time.
- T2 (later ablation): change routing while keeping residency policy fixed. Test compression/offload separately with matched comparisons.

If B1 cannot fit, select a smaller model pair for the primary controlled comparison. Record infeasible configurations separately, not as invented measurements. Keep task sequence, model revisions, context, generation settings, hardware, power settings and evaluator fixed. Randomize or counterbalance run order. Define cold/warm state; measure both. Start with deterministic task scoring (e.g. exact answers or offline unit tests) and a frozen task set with no private data. Use exploratory pilots for variance and sample-size planning, then freeze final evaluation and avoid tuning on it.

## Metrics

Primary: peak memory of prespecified resource, task success rate and end-to-end latency. Secondary: peak other memory resource, p95 latency, time to first token, tokens/s, model-load duration, failure/OOM rate and energy when suitable instrumentation exists. Record memory measurement interval, process/device scope, units and idle overhead. Count all assigned tasks including failures using predefined rules. Report cost assumptions separately; do not estimate energy from TDP alone.

## Analysis and reproducibility

Use paired tasks and repeated sessions; report distributions, absolute differences, relative memory savings and uncertainty intervals appropriate to the task/run dependence. Document failures and deviations. Check sensitivity to task mix and warm/cold execution. Publish manifest, protocol, code, sanitized raw logs, scripts and limitations subject to licensing. The [experiment template](../templates/experiment.md) governs run records.

## Deliverables and milestones

1. Literature review and validated inventory.
2. Baseline measurement harness and pilot logs.
3. Prototype scheduling policy, controlled comparison and ablation.
4. Technical report, reproducibility instructions and public artifacts after review.

## Risks and funding

Memory reduction may increase latency, and small models may not generalize to larger ones. Current GPU VRAM must be verified. Budget and funding scenarios are outside the scope of this public proposal; no funding application, quotation or award is claimed.
