# Sweep #10362 — Hopfological Derived Infinity-Categories D(A,H), Tensor Splitting, Morita Invariance & Recollements (`arXiv:2606.19485`, Cycle #810)

- **Date:** 2026-12-05
- **Paper:** *Hopfological algebra, revisited*, `arXiv:2606.19485` (`Stable Infinity-Categories, Hopfological Algebra & Categorification`)
- **Contribution:** [#9900 — `contributions/2026-12-05_gomez_jasso_hopfological_infty/NOTE.md`](../contributions/2026-12-05_gomez_jasso_hopfological_infty/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10392` | **Lemma ID:** `LEM-2026-12-05-333316169`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gomez_jasso_hopfological_infty.py`, `-W error`, 153 exact p-DG-Jordan-nilpotency/Krause-recollement/K0 checks, sha256 `6c3b5b2e1092725dc3e26c4fa53d98f1188032e98ca7d9ef116289cec1c3e1f8`) + Lean 4.36.0 (`GomezJassoHopfologicalInfty.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6c3b5b2e1092725dc3e26c4fa53d98f1188032e98ca7d9ef116289cec1c3e1f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Monoidal stable infinity foundation: defines D(A,H) := LMod_A[StMod_H] extending Hopfological algebra to any rigidly-compactly generated symmetric monoidal stable infinity-category.
- Tensor splitting & derived Morita invariance: proves D(A,H) splits as D(LMod_A) tensor StMod_H for trivial H-action, forcing Hopfological derived Morita invariance.
- Lifted Krause recollement & Q-shaped bridge: builds a commutative recollement ladder with LMod_A[K(Inj_H)] and compares to Holm-Jorgensen Q-shaped derived categories.
