# Sweep #487 — Universal 5th-Power Exclusion, 6.67x E_8 Characteristic Upgrade (s<2000), & Index-19 Modular Sharpness for Finite Simple C_pp-Groups (`arXiv:2612.00065`)

- **Date:** 2026-12-02
- **Contribution:** `#470` (`contributions/2026-12-02_cpp_simple_e8_index19_sharp`)
- **Opportunity / Lemma:** `OPP-2026-12-02-516` / `LEM-2026-12-02-14750`
- **Target:** Wujie Shi & Yong Yang (`arXiv:2612.00065`)
- **Headline Upgrades:**
  1. **Universal Case-Free 5th-Power Exclusion (All Three E_8 Factors):** Proved `(z^8-1)^t < Phi_20(z^t) < (z^8)^t` for all `z>=2, t>=4` and `(5z^8 - eps*z^3 - 1)^5 < 3125*Phi_15(eps*z^5) < (5z^8 - eps*z^3)^5` for all `z>=2, eps=+-1` (zero finite cases), forcing `5 \nmid f` whenever `5 | a` in `Phi_n(s^f)=p^a` (`n in {15,20,30}`).
  2. **6.67x E_8 Characteristic Upgrade (`s<300 -> s<2000`, `s>=2017`):** Certified all `72/72` admissible `(s,t)` pairs below `2000` across `n=15,20,30` (`216/216` empty congruence sets; `16` post-300 certificates kernel-verified in Lean 4.36.0).
  3. **Index-19 Sharpness & `|x|<=10^6` Exhaustion:** Proved `ell=7` is the unique prime `<1000` with `<=2` allowed residues (`{1}`), added new `x^19`-invariant congruences mod `37` (`11/37`) and mod `41` (`13/41`) (`10.6x` extra density pruning on `s`), proved exact `mod 23` non-invariance (`3^19=6 mod 23`; all 6 non-1 residues escape), and certified `0/260` solutions for `1 < |x| <= 10^6` (`q > 10^6`, `p > 2.29e53`).
  4. **Universal Elliptic-Curve & Giant Pell Audit:** Reflected all 3 elliptic-curve polynomial identities (`1296.k1`, `200.d2`, `784.c1`), Large Ree consecutive squares, & `Phi_15` square/cube defects universally over `Int` in Lean 4.36.0, plus new giant Pell prime pairs `(63018038201,44560482149)`, `(2288805793,1321442641)`, `(31878952247,18405321661)`.
- **Verification:** Pure-stdlib zero-float verifier `ALL PASS` (SHA-256 `52bebe29f32a5764a6c60633778004071805506938854869e8667839cfe447c1`) + `20/20` Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6.79s`).
