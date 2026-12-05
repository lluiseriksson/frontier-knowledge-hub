# Sweep #9303 — Higher Deligne-Beilinson Regulators, Mahler Measure, Fuglede-Kadison Determinants & Karoubi Chern Characters (`arXiv:2611.41042`, Cycle #650)

- **Date:** 2026-12-05
- **Paper:** *Entropy, Mahler measure, operator determinants and Chern characters*, `arXiv:2611.41042` (`Algebraic K-Theory & Operator Algebras / Diophantine Geometry`)
- **Contribution:** [#8969 — `contributions/2026-12-05_mahler_karoubi_regulator_duality/NOTE.md`](../contributions/2026-12-05_mahler_karoubi_regulator_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9333` | **Lemma ID:** `LEM-2026-12-05-333316009`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mahler_karoubi_regulator_duality.py`, `-W error`, 103 exact bicomplex/Wiener/trace checks, sha256 `58b2d46d70405e9bfabc5c590abfe1566ad54e104beca5ecda1cf2f83002733d`) + Lean 4.36.0 (`MahlerKaroubiRegulatorDuality.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `58b2d46d70405e9bfabc5c590abfe1566ad54e104beca5ecda1cf2f83002733d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Mahler-entropy-determinant unification (`sec:2`, `eq:5`, `eq:6`): nonvanishing of `f` on `T^d` is equivalent by Wiener's theorem to invertibility in `L^1(Z^d)` and `N Z^d`, identifying `m(f) = log det_{N Z^d}(f) = h_f` (algebraic entropy of `Z Z^d / (Z Z^d) f`).
Karoubi degree-1 determinant (`t2.3`, `t2.4`, `eq:17`): for any finite von Neumann trace `tau`, `log det_tau(a) = Re tau(ch_1^{rel}(theta^{-1}(a)))` in `C / 2 pi i tau(K_0(N))` using smooth endpoint-fixed paths `R_r(A)_1`.
Higher assembly product (`t5.1`-`t5.4`, `eq:29n`): pairing `[T^d] -> {t_1, ..., t_d}` in `K_d(C^infty(T^d))` with `ch_d^-({T^d}) = dt_1/t_1 ^ ... ^ dt_d/t_d` transports `ch_1^{rel}` to `ch_{d+1}^{rel}`, equating `Re Delta_{tau}(f) = Re Delta_{tau^d}({T^d} * f)` cleanly.
Tamme regulator bridge (`sec:6`): comparing topological Karoubi Chern characters on `C^infty(T^d)` with Deligne-Beilinson regulators explains `m(f) = <r_D {f, t_1, ..., t_d}, (2 pi i)^{-d} [T^d]>` in `K_{d+1}(Z[t_i^{+-1}, 1/f])`.
