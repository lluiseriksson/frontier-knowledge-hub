# Sweep #5201 — Sums of Several Linear Transformations (`arXiv:2612.05519`, Cycle #390)

- **Date:** 2026-12-04
- **Paper:** *Sums of Several Linear Transformations*, `arXiv:2612.05519` (`math.CO`)
- **Contribution:** [#5056 — `contributions/2026-12-04_sums_linear_transformations/NOTE.md`](../contributions/2026-12-04_sums_linear_transformations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5226` | **Lemma ID:** `LEM-2026-12-04-333315750`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Python verifier (`OVERALL: ALL PASS`) (SHA-256 `7725833a6d8f106fcad418afcb6429a598229def0e741ca435e2dbc6c0846cc3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified extremal `k=3` family `{I_d, C, J_1}` across `d=2,3,4`, exact matrix irreducibility span, and tightness deficit `3^d m^d - (3m-2)^d` (`m=1..20`).
- Exhaustively checked finite Christ HBL and cyclic sumset inequality `eq:cyclic-sets` on `(Z/qZ)^2` (`q=3,4`) plus `Fraction` cyclic functional HBL on `Z/3Z`.
- Verified Smith normal form fibre size `|ker L_i| = |det L_i|` in `(Z/36Z)^2` with adjugate divisibility mod `6`, and critical partition overlap `a(t) = b(Wt)` in `{4, 8}` on `(Z/6Z)^2`.
- Verified mixed-radix weight identity `2 sum b_j M_j = b_{h+1} - 1` with injective decoding (`315` vectors) and constructive Lean 4.36.0 proofs of `(6+4 sqrt 2)^2 = 68 + 48 sqrt 2` and `11.656854 < 6 + 4 sqrt 2`.
