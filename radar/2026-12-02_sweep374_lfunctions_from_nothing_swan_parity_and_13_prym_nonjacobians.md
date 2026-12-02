# Sweep #374 — L-Functions from Nothing: Formal Verification of Swan Conductor Bounds (prop:swan), Polarization-Parity Invariance (lem:parity) & All 13 Non-Jacobian Pryms (S_6 5-Cycle Primitivity for N=1274) (`arXiv:2612.02193`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Andrew R. Booker & Andrew V. Sutherland (University of Bristol / MIT) ([arXiv:2612.02193](https://arxiv.org/abs/2612.02193))
- **Contribution:** `contributions/2026-12-02_lfunctions-from-nothing-swan-parity-and-13-prym-nonjacobians` (#356)
- **Verification:** Python `0/0/0` (`278fe088b872aa39`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Swan Conductor Bounds & Abelian Surface Tame Criterion (`prop:swan`):** proves constructively `r = 2g - d - d_0 >= 0`, `r` even, `r = 0 <=> semistable`, and for all abelian surfaces (`g = 2`) every prime `p >= 7` forces `s_p(A) = 0`.
  - **Polarization-Degree Mod-2 Invariance (`lem:parity`) & `E^2` Sharpness Witness:** formalizes valuation invariance `deg_ell(lambda_B) == deg_ell(lambda_A) (mod 2)` blocking principal polarizations across the Q-isogeny class, plus the `E^2` `(1,1)` vs `(1,2)` counterexample when `End_Q(A) != Z`.
  - **Complete Table 1 Audit (All 13 Pryms `550..1456`) + Exhaustive 64-Subset Kernel Proof of `S_6` 5-Cycle Primitivity (`N = 1274`):** verifies good-reduction primes, `v_ell(d) = 1`, and proves in Lean 4 that no 2- or 3-element subset of `Fin 6` can be a block under a 5-cycle.
