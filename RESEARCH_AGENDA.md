# Research agenda

## Intelligence sovereignty

As artificial intelligence advances and the boundaries between biological and digital intelligence evolve, humanity faces a fundamental challenge: preserving individual sovereignty over intelligence while expanding its capabilities.

The integration of biological and digital intelligence may enable unprecedented cognitive enhancement. However, it also introduces risks involving dependency, surveillance, manipulation, unauthorized interference, unequal access and the concentration of control over intelligence.

NERTO Labs investigates the scientific and technological foundations necessary to ensure that advances in intelligence strengthen, rather than diminish, individual autonomy.

## Unifying research question

**How can humanity preserve and expand individual sovereignty over intelligence as biological and digital intelligence become increasingly integrated and mutually enhanced?**

Our research approaches this question through computational efficiency, autonomous AI systems, cognitive architectures, neurotechnology and the security of integrated intelligence systems.

We seek experimentally validated solutions that enable intelligence to remain accessible, private, secure, reliable and under meaningful individual control.

## Programs

| Program ID | Direction | Question | Priority | Rationale |
|---|---|---|---|---|
| AI-SYS | Efficient local AI | Can resource-aware scheduling reduce peak memory without unacceptable quality or latency loss? | P0 | Expected to be testable with the reported, not yet verified, equipment (see [infrastructure inventory](infrastructure/INFRASTRUCTURE.md)); potentially relevant to future funding applications (none claimed) |
| AGI-ORCH | Agent orchestration | How do scheduling, tool constraints and specialization affect success under fixed budgets? | P1 | Builds on the first project; avoid confounding inference and agency initially |
| COG-ARCH | Cognitive memory | Can associative and hierarchical retrieval improve long-context recall per token? | P1 | Expected to be testable at modest compute (unverified); distinct research question |
| NEURO | Neurotechnology | Which signal processing and knowledge representation gaps can be addressed in software? | P2 | Long-term direction; requires domain review and separate governance |

Priorities are proposed judgments, not measured rankings. Evaluate significance, novelty after literature review, feasibility, cost, reproducibility, risk and alignment. Review every 30 days. Limit active confirmatory projects to one until a repeatable benchmark pipeline exists. Do not assume novel contributions before reviewing prior art.

Foundation proposal: [NERTO-RP-000](proposals/NERTO-RP-000.md) (see [below](#foundation-proposal)). First project: [NERTO-RP-001](proposals/NERTO-RP-001.md). Secondary concept: [NERTO-RP-002](proposals/NERTO-RP-002.md). Program IDs match the [README program table](README.md#research-programs); project-to-program assignments are listed, as proposed, in the [README project index](README.md#initial-research-projects).

## Foundation proposal

[NERTO-RP-000](proposals/NERTO-RP-000.md) is a draft proposal, pending the researcher's approval. It proposes shared research infrastructure; its research questions and hypotheses concern that infrastructure and do not replace the program questions above. Its proposed program is AI-SYS, but it is meant to support the AI-SYS, AGI-ORCH and COG-ARCH programs and the agenda's sovereignty theme:

- AI-SYS: verified hardware characterization and reproducible local inference, building on the inventory verification and baseline harness that NERTO-RP-001 delivers under the approved roadmap. RP-001 does not depend on RP-000, but could use its diagnostic procedures and record conventions where they are ready.
- AGI-ORCH: multi-model orchestration and a bounded environment for model adaptation under human-approved protocols, proposed as infrastructure. Scientific studies of orchestration (a later NERTO-RP-001 phase or a separate proposal, to be decided) and of iterative learning (a separate future proposal, identifier pending) are not part of RP-000.
- COG-ARCH: deterministic evaluation and reproducibility records that NERTO-RP-002's retrieval experiments could reuse.
- Intelligence sovereignty: proposed isolation, data classification and human-governance controls intended to keep computation, models, data and permissions under the researcher's control.

RP-000 has no NEURO component and involves no human subjects. It does not change the questions or priorities above. The limit of one active confirmatory project still applies, and RP-000 does not take that slot from NERTO-RP-001.
