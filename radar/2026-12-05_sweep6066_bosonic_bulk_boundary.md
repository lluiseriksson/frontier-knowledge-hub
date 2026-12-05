# Sweep #6066 — Bosonic Dynamical Matrix Normal Forms & Bulk-Boundary Correspondences (`arXiv:2612.04660`, Cycle #436)

- **Date:** 2026-12-05
- **Paper:** *Many-body symmetry protected bulk-boundary correspondences for Bosonic dynamical matrices*, `arXiv:2612.04660` (`quant-ph`)
- **Contribution:** [#5890 — `contributions/2026-12-05_bosonic_bulk_boundary/NOTE.md`](../contributions/2026-12-05_bosonic_bulk_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6091` | **Lemma ID:** `LEM-2026-12-05-333315796`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `be58a716dc3f261d4bedd2a19d7e08f2d94b11523100508f5a934b2c4b4f2294`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified all 7 many-body symmetry normal forms EGE, Krein identities tau1 G^* tau1 = -G and tau3 G^dag tau3 = G, QBH commutator closure G_3 = -i[G_1, G_2], and light-like shear determinant invariance over exact Q[i].
Confirmed exact odd-chain Bosonic Kitaev Majorana-Boson zero modes L, R in ker G (N=3..11), symplectic commutator [L, R] = i*(M+1)*(-eps)^M (1458/16807 at N=11, t=1, d=2/5), and exact even-chain determinants det(N) = ((t-d)(t+d)/4)^M.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering Lorentz normal forms, shear cancellation, universal BKC recurrence and commutator sum, Barnett gap separation g^2 < g(g+2u), and SSH Pfaffian topological sign flips.
