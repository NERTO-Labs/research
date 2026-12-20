# Local research infrastructure — initial inventory

Status: draft reconstructed from researcher conversations; not independently inspected. Public-safe summary. Do not add private addresses, hostnames, keys, serial numbers, employer data or raw configuration exports.

| Component | Reported configuration / observation | Intended role | Verification needed |
|---|---|---|---|
| Alienware laptop | Intel Core Ultra 9 275HX, 32 GB RAM, RTX 5070 Laptop GPU, WSL2 Ubuntu | Development and small-model inference | Exact usable VRAM, drivers, CUDA/runtime, free disk, thermals |
| 2012 Mac mini | Ubuntu-based server, approximately 1 TB storage | Model archive and storage node | OS release, disk health, capacity/free space, backup and service state |
| Raspberry Pi 3 B+ | Pi-hole configured; Ethernet sharing to Mac mini was discussed and tested | Network connectivity and DNS | Current connectivity and DNS behavior; no public network details |
| Future compute node | Not acquired/confirmed in this record | Larger model experiments | Hardware design, power, cost and actual capacity |
| PostgreSQL/agent memory | Proposed | Experiment metadata / knowledge retrieval | Not confirmed deployed |

## Evidence already reported

A terminal transcript showed an SCP transfer of a revision-pinned Qwen2.5-0.5B-Instruct GGUF Q4_K_M model (approximately 469 MB), plus `SOURCE.txt`, `REVISION.txt` and `SHA256SUMS` from the archive to the laptop. This supports an archive-transfer workflow. It does not establish that checksum verification was executed successfully, all models are archived, or inference benchmarks ran. A model atlas was reported in earlier discussion as listing 47 models (whether it is planned or already exists, and the count, are unverified); actual inventory and licensing were not supplied when this repository was set up. See the [model manifest standard](MODEL_MANIFEST.md).

## Proposed topology

Development/inference laptop accesses archive storage via the local network. Raspberry Pi provides network/DNS support. A future dedicated compute node could use the same archive. Exact topology must be verified. Keep raw weights, experiment logs and private datasets outside public Git; publish reviewed manifests and code.

## Verification plan (read-only examples)

Run on the appropriate Linux machine, with the researcher's permission. Review outputs locally and redact before sharing.

```bash
lscpu
free -h
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
df -h
cat /etc/os-release
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
```

The last command applies only where NVIDIA drivers are available. WSL memory limits may differ from host RAM. Verify archive integrity from its directory with `sha256sum -c SHA256SUMS` if its entries are relative and safe. Record actual command outputs privately, date and checks performed. Verify a separate backup and restore test before relying on the archive. Do not confuse disk capacity with RAM or VRAM.

## Verification status

As of 2026-12-20, no verification results have been recorded for this inventory. The approved roadmap's Days 1–14 inventory verification and, if approved, workstreams WP-01, WP-02, WP-03 and WP-06 of the proposed [NERTO-RP-000](../proposals/NERTO-RP-000.md) would fill in this table, with sanitized results only. Raw outputs stay private, following that proposal's [diagnostic-information rule](../proposals/NERTO-RP-000.md#resources-and-risk).

| Capability | Status | Evidence | Proposed workstream |
|---|---|---|---|
| CPU, RAM, GPU model and OS | Reported, not verified | Researcher conversations (inventory table above) | WP-01 |
| Usable VRAM, storage, drivers and runtimes | Not assessed | None | WP-01 |
| Thermal limits, power draw and stability under sustained load | Not assessed | None | WP-01 |
| Virtualization support; container, VM and microVM isolation | Not assessed | None | WP-02 |
| Host security (Secure Boot, TPM, disk encryption) | Not assessed; detailed results stay private unless a sanitized summary is approved | None | WP-02 |
| Local inference | One model transfer reported; loading and inference not verified | [Model manifest standard](MODEL_MANIFEST.md) | WP-03 |
| Parameter-efficient training (for example LoRA) | Not assessed | None | WP-06 |

WP-02 would cover the development laptop only. The archive node and network devices stay out of its scope unless the researcher approves otherwise.
