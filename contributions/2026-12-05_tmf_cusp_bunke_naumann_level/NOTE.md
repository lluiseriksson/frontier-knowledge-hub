# Joint Annihilation of Bunke--Naumann Invariants at Level `Gamma_0(N)` in `TMF` (arXiv:2609.11924)

- **Authors:** Yuqi Li (Stony Brook), Hao-Yu Sun (UT Austin)
- **Core Results:**
  - **All-Cusp Annihilation (`Thm thm:main (i), (v)`):** For every `N > 1` and every integral weakly holomorphic modular form `h in M^!_{4K}(SL_2(Z); Z)`, proves `[h / 2] = 0` in the joint all-cusp value group of `Phi_N^partial: TMF_0(N) -> K_N^partial` via an explicit holomorphic weight-2 form `F_p` congruent to `1 mod 2` at both cusps, implying `b_N^partial(iota_N(a a')) = 0` for all `a in pi_{8k+1} TMF`, `a' in pi_{8k'+2} TMF`.
  - **Level-3 `nu delta^m` Residue Detection (`Thm thm:main (ii)-(iv)`):** Shows `Tor pi_{48m+3} TMF_0(3) = Z/2{nu delta^m}` (vanishing in `48m + {11,19,27,35,43}`) and proves `b_3^partial(nu delta^m) = rho_{3,6m}^partial([E_2 Delta^{2m} / 24])` has exact order `2`, realizing `im b_3^partial = Z/2` in stem `8K+3` iff `K == 0 mod 6`.
- **Verification:** `verify_tmf_cusp_bunke_naumann_level.py` + `TmfCuspBunkeNaumannLevel.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
