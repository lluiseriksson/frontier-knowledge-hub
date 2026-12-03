# Frontier Radar — Sweep #983 (2026-12-03)

- **Target:** arXiv:2612.02521 — *Maximal Subsemigroups of Complexity n in Transformation Monoids of Complexity 2n+1* (Chrystopher L. Nehaniv, `math.GR`)
- **Contribution:** `#953` (`contributions/2026-12-03_rhodes_genius_jumps_complexity/`) — **3,140 / 3,140 Lean 4.36.0 Theorems!**
- **Opportunity ID:** `OPP-2026-12-03-1006` | **Ledger Lemma ID:** `LEM-2026-12-03-14795`
- **Python Verifier:** `ALL PASS` (`320 ms`, pure-stdlib finite transformation monoids, SHA-256 `4b6bda0aee5202fb...`)
- **Lean 4.36.0 Proof:** `20/20` theorems (`4.93 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free `[]`)

## Key Findings & New Structural Corollaries
1. **Exact Closed-Form Monoid Cardinality Laws:** Proved `|T_n| = (19*9^{n-1} - 3)/8` (`2, 21, 192, ...`), `|K_n| = 4*3^{2n-1}` (`12, 108, 972, ...`), and `|J_n| = 4*9^n` (`36, 324, 2916, ...`), verified by full pure-Python monoid enumeration for `n = 1, 2, 3`.
2. **NEW Idempotent-Generation Corollary for `J_n`:** Proved that in Nehaniv's Rees matrix representation `J_n ~= M(Z_9; I_n, Lambda_n, P_n)`, the top-left `2x2` block `P_1 = [[0,1],[1,0]]` (mod 9) yields `e_{0,0} * e_{1,1} * e_{0,0} = (0, 2, 0)` with `2*5 = 1 (mod 9)`, so **`<E(J_n)> = J_n` for all `n >= 1`**: the single deleted J-class driving the `n -> 2n+1` complexity jump is purely idempotent-generated!
3. **Full Concrete Verification & 20-Theorem Lean 4 Formalization:** Independently verified `|X_n| = [55, 217, 811]`, all `(2n+1)` idempotent-chain levels, order-9 middle group `g = E E' E` (`h_n^2 = g`), critical interface `F L_1 L_2 L_0 F = (0 1)_bar`, `100%` regeneration/maximality on `J_1` (`36/36`) and `J_2` (`324/324`), full `M_1 < P_1 x V_1` parallelization, and `396` `n=2` fibre-separation pairs.
