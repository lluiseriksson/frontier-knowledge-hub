# Sweep #17678 — Two Isaacs pi-Partial Character Degrees & pi-Length Bound (`arXiv:2612.07769`, Cycle #1451)

- **Date:** 2026-12-08
- **Paper:** *Groups with two distinct irreducible Isaacs pi-partial character degrees*, `arXiv:2612.07769` (`math.GR`)
- **Contribution:** [#16531 — `contributions/2026-12-08_isaacs_partial_character_degrees/NOTE.md`](../contributions/2026-12-08_isaacs_partial_character_degrees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-17708` | **Lemma ID:** `LEM-2026-12-08-333316810`
- **Verification:** **CLEAN PASS** — exact S_4 pi={2} normal series + coprime Clifford & permutation character verifier (SHA-256 `7c461b1e9110ca406bc65635d448d779b5fa5851a8e6ee562fe8e3dd04ee85cc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Every `phi in I_pi(G)` is monomial (making `G` an `M_pi`-group) whenever `G` is `pi`-separable with `cd_pi(G) = {1, m}` (`m > 1`).
- Mixed Hall `sigma'`-subgroup split forces `theta(1) = m_{pi'}` via coprime partial-Clifford divisibility, and `(1_H)^G` contains no nonlinear constituents.
- Explicit 3-factor `(pi, pi', pi)` normal series `1 <= C <= A <= G` establishes `l_pi(G) <= 2` (`pi`-solvability), sharp on `S_4` (`pi={2}`, series `1<=V_4<=A_4<=S_4`).
