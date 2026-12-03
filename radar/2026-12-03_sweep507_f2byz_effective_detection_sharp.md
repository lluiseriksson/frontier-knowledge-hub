# Sweep #507 — 2.5x Quotient-Bound Sharpening, (log log D)^(2/5) Capacity Upgrade, Table 2 Completion & Zero-GAP/Zero-Singular Proofs for F_2-by-Z Effective Detection (`arXiv:2612.00365`)

- **Date:** 2026-12-03
- **Contribution:** `#491` (`contributions/2026-12-03_f2byz_effective_detection_sharp`)
- **Opportunity / Lemma:** `OPP-2026-12-03-535` / `LEM-2026-12-03-14755`
- **Target:** Jun Ueki (`arXiv:2612.00365`)
- **Headline Upgrades & Certifications:**
  1. **2.5x Sharpening of Remark `rem:freegroups` (`M/60 -> M/24`):** Proved that `S_4 x C_r` (order `24r`, non-congruence since `S_4` is a quotient) is 2-generated for every odd `r >= 3` via `((12), 1), ((1234), 0)` (certified `r=3,5,7,11,13` in Python + `S_4 x C_3` in Lean kernel), sharpening `log N_M >= (1+o(1)) M/60` by `2.5x` to `log N_M >= (1+o(1)) M/24`!
  2. **Unconditional `(log log D)^(2/5)` & `(log log D)^(1/3)` Sharpening of Theorem F (`prop:capacity`):** Properly inverted `p^(5/2)/log p >> log D` and `p^3/log p >> log D` without dropping `1/log p`, upgrading both capacity lower bounds unconditionally.
  3. **Table 2 Completion (`p=13, 17`) & Exhaustive Zero-Hit Minimality at `p=17`:** Independently certified all 6 rows of Table 2 (identifying exact `T=63` period-4 witness `[2,2,3,3]`), completed blank columns for `p=13` (`T=240,236`, det `q=17` via `Fix 15 != 21`) and `p=17` (`T=24,504,476`, det `q=19` with equal `Fix 19 = 19`, separated by higher cycles), and proved across all `303` nontrivial `Lambda_13`-multiples (`m=1..101, k in {-1,1,3}`) that zero smaller multiples fool `q=17`.
  4. **Resolution of `T=1350` `q=5` Mystery & Zero-GAP/Zero-Singular Proofs for `T=8`:** Certified in Python & Lean kernel that `T=1350` (`(4,337)` vs `(1,6,1,167)`) has identical level-wise cycle spectra across all 5 Markoff levels `kappa=0..4` of `F_5^3` (proving `sigma_5` is strictly coarser than `X_{A_5}` where `1980 != 2220`); verified zero-GAP `S_4` counts (`[6,2,1]` vs `[2,2,2,2,1]`, `744 vs 888`) and zero-Singular elliptic curve `E: y^2=(x-3)(x^2-5)` for `7 <= q <= 43` plus universal Lean proofs of both fixed curves!
- **Verification:** Pure-stdlib zero-float verifier `ALL PASS` (SHA-256 `c4871e974d3d9e2fe46979da4e4dd1c35b95159ba7026c338c5ac3cdceec185e`, `3.73s`) + `20/20` Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
