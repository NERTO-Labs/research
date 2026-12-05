# Initial 90-day roadmap

Relative to researcher approval of this plan; dates and milestones are targets, not completed work.

| Period | Work | Acceptance criteria |
|---|---|---|
| Days 1–14 | Review repository, verify inventory, scope RP-001, begin literature search | Reviewed docs; actual GPU memory, OS and storage measured; annotated sources and an explicit gap statement, or a documented finding that no gap was established |
| Days 15–30 | Build minimal baseline harness and run exploratory trials | One pinned small model, one fixed task set, one run manifest, raw logs and repeatable measurement procedure |
| Days 31–45 | Freeze confirmatory protocol, check power and resource constraints, optionally prepare a funding application | Reviewed protocol with baseline and thresholds; if pursued, quotes and eligible costs checked outside the public repository; no unsupported claims |
| Days 46–70 | Implement resource-aware policy, execute paired tests and ablations | Logged runs including failures; no final-set tuning; analysis script and uncertainty estimates |
| Days 71–90 | Evaluate results and prepare report | Reproduction instructions; claims tied to evidence; limitations; publication review |

## Decision gates

- If baseline is unstable, improve measurement before adding optimization.
- If no novel gap is established, reframe as replication or engineering rather than claim novelty.
- If hardware is insufficient, reduce scale, use approved compute credits or revise scope; do not assume grant funding.
- If the proposed approach fails, document tradeoffs and decide whether to iterate or stop.

Funding applications are optional and may be submitted earlier if program requirements and evidence permit.
