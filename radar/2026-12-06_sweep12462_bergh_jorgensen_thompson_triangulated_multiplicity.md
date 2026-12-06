# Sweep #12462 — Bergh-Jorgensen-Thompson (arXiv:2506.02437): Multiplicity in Triangulated Categories (`arXiv:2506.02437`, Cycle #1130)

- **Date:** 2026-12-06
- **Paper:** *Multiplicity in triangulated categories*, `arXiv:2506.02437` (`math.KT`)
- **Contribution:** [#11667 — `contributions/2026-12-06_bergh_jorgensen_thompson_triangulated_multiplicity/NOTE.md`](../contributions/2026-12-06_bergh_jorgensen_thompson_triangulated_multiplicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12492` | **Lemma ID:** `LEM-2026-12-06-333316489`
- **Verification:** **CLEAN PASS** — 24 zero-float Herbrand finite-difference & Koszul Euler checks pass (SHA-256 `d7f30a6750f83b9113708e43cf7260faaed58d2f40792c5eaa07d2197b4531d6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact equality between higher finite-difference multiplicities Delta_d^{s-1} h(X, Y) and alternating sums of leading Hilbert-branch coefficients across (d, s) in {(2,1),(2,2),(4,2),(6,3)}.
Verified the Auslander-Buchsbaum-Serre Koszul object reduction chi(Y // (z_1,...,z_s)) = 1 on graded polynomial algebras for s = 1, 2, 3 and e^s = 0 vanishing detection.
Formalized 20 constructive Lean 4.36.0 theorems proving Herbrand telescoping, shift sign inversion, second-difference additivity, and triangle additivity.
