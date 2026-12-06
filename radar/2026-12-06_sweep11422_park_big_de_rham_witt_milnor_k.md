# Sweep #11422 — Characteristic-Free Relative Improved Milnor K-Theory via Big de Rham-Witt Forms (`arXiv:2512.01254`, Cycle #980)

- **Date:** 2026-12-06
- **Paper:** *The big de Rham-Witt forms over fields and motives of non-reduced schemes*, `arXiv:2512.01254` (`Milnor K-Theory, de Rham-Witt Forms & Motivic Cohomology`)
- **Contribution:** [#10760 — `contributions/2026-12-06_park_big_de_rham_witt_milnor_k/NOTE.md`](../contributions/2026-12-06_park_big_de_rham_witt_milnor_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11452` | **Lemma ID:** `LEM-2026-12-06-333316339`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_park_big_de_rham_witt_milnor_k.py`, `-W error`, 169 checks) + Lean 4.36.0 (`ParkBigDeRhamWittMilnorK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b1fce94fce8e30db7dae2a0d17bbe9904446e083b6b2ae7f8408d75d6522f88e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Characteristic-Free Milnor / Big de Rham-Witt Theorem (Section 1): resolves the 50-year relative Milnor K-group problem in char p > 0 via algebraic cycles without formal logarithms.
- Vanishing Cycles of Non-Reduced Motives (Abstract & Sections 4-6): identifies W_m Omega^{n-1}_k as vanishing cycles of Elmanto-Morrow motivic cohomology and builds extended dlog maps.
