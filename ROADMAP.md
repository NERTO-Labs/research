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
