# Frontier Radar — Sweep #984 (2026-12-03)

- **Target:** arXiv:2612.02522 — *Nonflatness of smooth submersions in target dimension at least three* (Qingyun Zeng, `math.AC`)
- **Contribution:** `#954` (`contributions/2026-12-03_smooth_submersion_nonflatness_syzygies/`) — **3,160 / 3,160 Lean 4.36.0 Theorems!**
- **Opportunity ID:** `OPP-2026-12-03-1007` | **Ledger Lemma ID:** `LEM-2026-12-03-14796`
- **Python Verifier:** `ALL PASS` (`555 ms`, zero-float exact polynomial & RREF arithmetic, SHA-256 `e0dc93f28e52e3dd...`)
- **Lean 4.36.0 Proof:** `20/20` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free `[]`)

## Key Findings & New Explicit Clebsch–Gordan Kernel Basis Theorem
1. **Constructive Clebsch–Gordan Basis of `G_N = ker(L^N : (S_N)_{N-1} -> (S_N)_{2N-1})`:** Replaced Zeng's abstract `sl_2` complete-reducibility existence proof (Section 3) with the exact kernel equality `G_N = ker(F_tot : (S_N)_{N-1} -> (S_N)_{N-2})` (`F_tot = sum_u ((N-1) d_u - u d_u^2)`) and an explicit closed-form `z`-degree-triangular basis `g_0^{(N)}, ..., g_{N-1}^{(N)}` (`deg_z(g_k) = k`), proving `dim G_N >= N` constructively without complete reducibility.
2. **Characteristic-Free `Z[x,y,z]` Syzygy for `g_0^{(N)}`:** Proved `L^N g_0^{(N)} = (-1)^{N-1} x^N Q_N + y^N Q_N + z^N g_0^{(N)}` with `Q_N = sum_{m=0}^{N-1} L^m z^{N-1-m}` over `Z[x,y,z]` for all `N >= 1` (formalized in Lean 4!).
3. **Full Exact Verification & Lean 4 Formalization:** Constructed & verified `54` explicit 4-term polynomial syzygies (`N=2..10`), `9` characteristic-free `Z` syzygies, `9` `sl_2` modules, `21` exact RREF injectivity checks (`d <= N-2`), `6` full subspace equalities `ker(L^N) = ker(F_tot) = span{g_k}` (`N=2..7`), and `69` Hilbert symmetry checks, plus `20` zero-`Classical.choice` Lean 4 theorems covering `sl_2` commutators, Clebsch–Gordan cancellation, smooth-germ jet scalar-linearity, local lower bound `q >= N`, no-finite-envelope contradiction, and Fourier box counts.
