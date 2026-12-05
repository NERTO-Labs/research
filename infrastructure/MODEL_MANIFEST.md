# Model archive manifest standard

The model atlas reported in earlier discussion (existence, contents and model count unverified) and a complete archive listing were not supplied when this repository was set up. This document defines the index format; it is not a list of 47 archived models.

For each model, record model ID, upstream repository, immutable revision, modality, architecture and parameter count if known, license URL and redistribution constraints, weight format/quantization, file name, exact bytes, SHA-256, download date, archive status, verification date, runtime compatibility and inference test status. Distinguish downloaded, checksum-verified, load-tested, benchmarked and missing. A checksum detects unexpected changes relative to a trusted manifest; it is not proof of authenticity by itself.

| Model | Format | Status | Evidence |
|---|---|---|---|
| Qwen2.5-0.5B-Instruct | GGUF Q4_K_M | Transfer reported; integrity and inference test unverified | Prior terminal transcript showed weight and metadata transfer |

Do not publish raw weights or restricted metadata without checking license terms. Keep storage paths and credentials private. Maintain a separate backup; storage redundancy alone is not a backup.
