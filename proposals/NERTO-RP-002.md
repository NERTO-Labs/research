# NERTO-RP-002 — Human-inspired memory architectures for LLMs

Status: exploratory concept, E0, RML-0. Classification: to be confirmed. Responsible researcher: to be confirmed. No funding or completed trials claimed. No claim that LLM attention and human memory share an identical mechanism.

## Research question

Can structured associative, hierarchical or location-inspired indexing improve retrieval and task completion in long-context LLM workflows under a fixed context-token budget?

## Motivation and prior-art questions

Human mnemonic strategies such as method of loci, chunking and associative cues inspire possible software mechanisms. Review cognitive-science evidence, long-context position effects, retrieval-augmented generation, graph retrieval, hierarchical memory and agent memory before claiming a gap. Biological analogy is an inspiration, not proof of mechanism or benefit.

## Candidate experiment

Use synthetic or appropriately licensed documents with answerable questions and known evidence positions. Compare full-context prompting (where feasible), tuned vector retrieval, keyword or hybrid retrieval and an associative/hierarchical indexing approach. Match underlying model and token budget for retrieval-based conditions; report full-context cost separately. Control document length, task difficulty and evidence position. Separate index tuning data from the held-out set. Evaluate answer accuracy, evidence recall, distractor errors, input tokens, latency, index build cost and storage. Ablate hierarchy and associative links individually.

Candidate hypothesis (prospective; untested, not a result): compared with the retrieval baselines above, structured indexing improves evidence recall at the same token budget, with answer accuracy no worse than a margin to be prespecified before confirmation. Define meaningful margins and controls after literature review and exploratory pilots, before confirmation. No human-subject experiments are proposed in this phase.

## Deliverables

Annotated review, operational hypothesis, protocol, small reproducible benchmark and a report including negative outcomes. Start after RP-001 baseline pipeline is reliable, or earlier only if scope and resources are approved.
