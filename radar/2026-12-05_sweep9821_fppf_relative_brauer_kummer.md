# Sweep #9821 — Characteristic-Free Relative Kummer Sequence & Brauer Map in fppf Topology (`arXiv:2609.04760`, Cycle #714)

- **Date:** 2026-12-05
- **Paper:** *Relative Brauer groups and Kummer Sequence without characteristic constraint in fppf-topology*, `arXiv:2609.04760` (`Arithmetic & Algebraic Geometry (Relative Brauer Groups / fppf Cohomology)`)
- **Contribution:** [#9437 — `contributions/2026-12-05_fppf_relative_brauer_kummer/NOTE.md`](../contributions/2026-12-05_fppf_relative_brauer_kummer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9851` | **Lemma ID:** `LEM-2026-12-05-333316073`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_fppf_relative_brauer_kummer.py`, `-W error`, 183 exact fppf-Kummer/torsion-index/subintegral checks, sha256 `d0465280635421e6669800588e74a5ded35912299d57c821ac94b23bc2a87cd5`) + Lean 4.36.0 (`FppfRelBrauerKummer.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d0465280635421e6669800588e74a5ded35912299d57c821ac94b23bc2a87cd5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sheaf-torsor Brauer map (`Theorem thetafp`): constructs `theta_fppf: Br(f) -> H^1_fppf(S, (f_* O_X^x / O_S^x)_fppf)` using sheaf torsors where Cech-vs-fppf comparison fails.
- Characteristic-free relative Kummer sequence (`Theorems 2 & 3`): proves short exactness of `0 -> mu_n^f -> I_fppf --[n]--> I_fppf -> 0` and exact `0 -> Pic(f) otimes Z/nZ -> H^1_fppf(S, mu_n^f) -> _n H^1_fppf(S, I_fppf) -> 0` for any finite flat `f: X -> S` and all `n >= 1`.
- Subintegral vanishing vs `p^k` obstructions (`Theorem 4`): establishes `H^i_fppf(Spec A, mu_n^f) = 0` (`i >= 0`) for finite subintegral `A -> B` with `n in A^x`, contrasting non-vanishing for `n = p^k` in char `p`.
