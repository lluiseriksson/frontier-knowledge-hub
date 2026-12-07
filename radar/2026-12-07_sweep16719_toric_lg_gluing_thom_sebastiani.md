# Sweep #16719 — Gluing of Toric Landau-Ginzburg Models via Thom-Sebastiani Sums (`arXiv:2612.07607`, Cycle #1382)

- **Date:** 2026-12-07
- **Paper:** *Thom-Sebastiani sums for fiber products of matrix factorizations and the gluing of toric Landau-Ginzburg models*, `arXiv:2612.07607` (`math.AG`)
- **Contribution:** [#15642 — `contributions/2026-12-07_toric_lg_gluing_thom_sebastiani/NOTE.md`](../contributions/2026-12-07_toric_lg_gluing_thom_sebastiani/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16749` | **Lemma ID:** `LEM-2026-12-07-333316741`
- **Verification:** **CLEAN PASS** — 179/179 del Pezzo toric LG gluing, polar duality & quantum period checks pass (SHA-256 `d6b824e92fdcab53d415f6f335b9442f276602dbab4f83e1bad29cd8f32cb261`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified all 5 smooth toric del Pezzo Hori-Vafa potentials (P^2, P^1xP^1, Bl_{1..3} P^2) and all 15 glued 3D Laurent potentials phi_{ij,kappa} via toric quotient slicing (prop:toric-quotient).
- Verified polar duality, quantum period constant-term coefficients (including c_1=0, c_3>0, c_6>0 on index-3 P^2 * P^2 and c_2/c_4>0 on even-index gluings), and Lagrange multiplier opposite-sign identity (thm:gluing-general).
- Proved 20 zero-axiom constructive Lean 4.36.0 theorems for toric Picard-rank sums and Landau-Ginzburg gluing identities.
