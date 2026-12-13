# Contributing

Thank you for your interest in NERTO Labs research. This repository is maintained by a single responsible researcher, who reviews and merges every change.

## How to propose a change

1. For anything beyond a typo or broken link, open an issue first describing the problem or proposal.
2. Fork the repository and open a pull request against `main`. Direct pushes to `main` are blocked.
3. Every pull request needs the `validate-docs` check to pass and an approving review from the maintainer (see [.github/CODEOWNERS](.github/CODEOWNERS)). Workflows on pull requests from forks run only after the maintainer approves them.
4. Before opening a pull request, run the same checks locally: `python3 -I .github/scripts/validate_docs.py` (Python 3 standard library only). It checks links and anchors, research and program IDs, proposal status lines and the README project index.
5. Write access is not granted by default.

## Research standards for contributions

- Follow the [scientific methodology](METHODOLOGY.md), [research principles](PRINCIPLES.md) and [agent instructions](AGENTS.md).
- Label every claim accurately: proposal, hypothesis (prospective), exploratory observation or measured result. Use the evidence (E0–E5) and maturity (RML-0 to RML-8) labels as described in [how to read status labels](README.md#how-to-read-status-labels); they are not peer-review status. Never add invented citations, data, results, affiliations or funding claims.
- Cite primary sources with enough detail to check them. A link alone is not evidence that a source was reviewed.
- Disclose material AI assistance in the pull request description.
- Use the [templates](templates/) and the [publication checklist](governance/PUBLICATION_CHECKLIST.md).

## What must never be committed

Credentials, private keys or tokens; private IP addresses, hostnames or device identifiers; personal data; employer or third-party confidential material; model weights or other large binaries; restricted datasets. Publish reviewed manifests instead (see [model manifest standard](infrastructure/MODEL_MANIFEST.md)). Keep local-only material in a `private/` folder at the repository root, which Git ignores.

## Licensing

No license notice is present and no software, documentation or data license has been selected yet (see [status and licensing](README.md#status-and-licensing)). GitHub's Terms of Service apply contributions under a repository's license only when the repository contains a license notice, so contribution terms are not yet defined. Until they are, the maintainer may decline contributions whose licensing would be unclear.
