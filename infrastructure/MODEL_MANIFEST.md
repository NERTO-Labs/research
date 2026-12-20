# Model archive manifest standard

The model atlas reported in earlier discussion (existence, contents and model count unverified) and a complete archive listing were not supplied when this repository was set up. This document defines the index format; it is not a list of 47 archived models.

For each model, record model ID, upstream repository, immutable revision, modality, architecture and parameter count if known, license URL and redistribution constraints, weight format/quantization, file name, exact bytes, SHA-256, download date, archive status, verification date, runtime compatibility and inference test status. Distinguish downloaded, checksum-verified, load-tested, benchmarked and missing. A checksum detects unexpected changes relative to a trusted manifest; it is not proof of authenticity by itself.

Record the tokenizer for every model, as [methodology §4](../METHODOLOGY.md#4-computational-ai-standards) requires. For [NERTO-RP-000](../proposals/NERTO-RP-000.md) and any later adaptation work, also record four fields: model family, intended role in the project, training compatibility (whether the license allows fine-tuning, and whether an available weight format and training framework support it on the measured hardware) and lineage.

Each derived model (an adapter, or merged or fine-tuned weights) would record:

- base model and exact revision;
- training dataset IDs (NERTO-DS-NNN);
- training configuration checksum;
- code commit;
- experiment ID (NERTO-RP-NNN-EXP-NNN);
- parent version;
- SHA-256 of the adapter or weights;
- evaluation results;
- the keep-or-reject decision;
- the license check, made at the primary source: whether fine-tuning, distributing derivatives and training on model outputs are allowed, and any attribution duties.

Derived weights of any size stay outside Git, like all other weights. Keeping a model within an experiment does not approve its release.

The table below is a summary index; complete records carry every field above. It currently holds one incomplete entry.

| Model | Format | Status | Evidence |
|---|---|---|---|
| Qwen2.5-0.5B-Instruct | GGUF Q4_K_M | Transfer reported; integrity and inference test unverified | Prior terminal transcript showed weight and metadata transfer |

Do not publish raw weights or restricted metadata without checking license terms. Keep storage paths and credentials private. Maintain a separate backup; storage redundancy alone is not a backup.
