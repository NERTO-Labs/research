# Initial 90-day roadmap

Approved by the researcher on 2026-12-13, which is Day 1. Dates and milestones are targets, not completed work.

| Period | Target dates | Work | Acceptance criteria |
|---|---|---|---|
| Days 1–14 | 2026-12-13 to 2026-12-26 | Review repository, verify inventory, scope RP-001, begin literature search | Reviewed docs; actual GPU memory, OS and storage measured; annotated sources and an explicit gap statement, or a documented finding that no gap was established |
| Days 15–30 | 2026-12-27 to 2027-01-11 | Build minimal baseline harness and run exploratory trials | One pinned small model, one fixed task set, one run manifest, raw logs and repeatable measurement procedure |
| Days 31–45 | 2027-01-12 to 2027-01-26 | Freeze confirmatory protocol, check power and resource constraints, optionally prepare a funding application | Reviewed protocol with baseline and thresholds; if pursued, quotes and eligible costs checked outside the public repository; no unsupported claims |
| Days 46–70 | 2027-01-27 to 2027-02-20 | Implement resource-aware policy, execute paired tests and ablations | Logged runs including failures; no final-set tuning; analysis script and uncertainty estimates |
| Days 71–90 | 2027-02-21 to 2027-03-12 | Evaluate results and prepare report | Reproduction instructions; claims tied to evidence; limitations; publication review |

## Decision gates

- If baseline is unstable, improve measurement before adding optimization.
- If no novel gap is established, reframe as replication or engineering rather than claim novelty.
- If hardware is insufficient, reduce scale, use approved compute credits or revise scope; do not assume grant funding.
- If the proposed approach fails, document tradeoffs and decide whether to iterate or stop.

Funding applications are optional and may be submitted earlier if program requirements and evidence permit.

## Proposed: integrating NERTO-RP-000 (not approved)

This section is a proposal awaiting the researcher's approval. It changes none of the following: the approved schedule above, the decision gates, or the limit of one active confirmatory project ([research agenda](RESEARCH_AGENDA.md#programs)). If approved, it would be adopted as a dated amendment.

| RP-000 phase | Relation to the approved schedule | Depends on |
|---|---|---|
| 0: hardware, security, environment, data classification, diagnostics, budgets | Inventory verification is already planned for Days 1–14. Security, data classification, diagnostics handling and budgets would be new work | Researcher permission for read-only diagnostics; raw outputs kept private, only reviewed sanitized summaries published |
| 1: pinned small model, runtime, environment, baseline | The same work as the Days 15–30 baseline harness, to be built once under NERTO-RP-001 and counted once | Phase 0 inventory verified |
| 2: evaluators, benchmarks, reference solutions, isolation, analysis | Evaluator, benchmark and analysis work overlaps the Days 15–45 task-set, measurement and protocol work. Execution isolation would be new work; any isolation setup that changes the shared machine's host security, drivers, runtimes or virtualization waits until RP-001's confirmatory runs end (planned Day 70) or is recorded as an RP-001 deviation | Phase 1 exit; isolation validated before any unattended run of model-generated code |
| 3–7: orchestration, adaptation, bounded iterative learning, confirmatory comparisons, report | Not scheduled: after Day 90 or by an approved amendment, with the researcher's approval to start | Exits of phases 0–2; approved protocols; a named responsible researcher; RP-001's confirmatory work not displaced |

Safeguards for NERTO-RP-001:

- From the point RP-001 pins its run environment until its confirmatory runs end (planned Days 15–70), the RP-001 machine gets no host security, driver, runtime or virtualization changes beyond RP-001's own recorded setup, and runs no concurrent training. Any other change, including a security update that should not wait, is applied only with the researcher's approval and recorded as an RP-001 deviation.
- RP-001's baseline harness stays an RP-001 deliverable.

Resource implications:

- one researcher's time;
- the laptop's GPU memory, thermal limits and storage are unverified;
- training artifacts, adapters and checkpoints need storage outside Git;
- no paid or cloud compute is assumed.

Decisions needed:

- whether to approve RP-000's registration;
- whether phase 0–2 work counts toward the existing Days 1–45 items;
- when phases 3–7 may start;
- the resource limits for any training run.
