# Three internal arcs per node in unshifted ornaments (a partial answer to Aceska, Lort, Ripperger and Wilcher)

**Authors:** Haobo Ma, Wenlin Zhang

For Question 1.11 of Aceska, Lort, Ripperger and Wilcher (arXiv:2611.10196v1, §1.2, p. 4), we use pairs of directed cycles to attain the minimum of 3s internal arcs in an unshifted ornament with s attachment nodes and k vertices whenever s ≥ 5 and k ≥ 8s + 2. The base order may vary. For odd s ≥ 5 the cycles have lengths s and 2s. For even s ≥ 6 two pairs suffice already at k ≥ 8s. For three nodes the minimum is nine arcs for k ≥ 13.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25616996](https://doi.org/10.5281/zenodo.25616996)
- Concept DOI: [https://doi.org/10.5281/zenodo.25616995](https://doi.org/10.5281/zenodo.25616995)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [aceska-lort-ripperger-wilcher-scaled-site-counts](https://mathesis-omega-research.apps.chrono-ai.fun/papers/aceska-lort-ripperger-wilcher-scaled-site-counts?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Three internal arcs per node in unshifted ornaments (a partial answer to Aceska, Lort, Ripperger and Wilcher). Mathesis, version 3. https://doi.org/10.5281/zenodo.25616996

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/EdgeLabeling/DDMOGWeightedThreeSites/Scaled.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
