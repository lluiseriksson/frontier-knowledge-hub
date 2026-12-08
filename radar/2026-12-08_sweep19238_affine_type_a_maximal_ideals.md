# Sweep #19238 — Complete Classification of Maximal Ideal Generators Q_k for V^k(sl_n) at All Noncritical Levels (`arXiv:2612.08670`, Cycle #1676)

- **Date:** 2026-12-08
- **Paper:** *Maximal Ideals of Affine Vertex Algebras in Type A at All Levels*, `arXiv:2612.08670` (`Vertex Algebras, Representation Theory & Lie Theory (math.RT, math.QA)`)
- **Contribution:** [#17847 — `contributions/2026-12-08_affine_type_a_maximal_ideals/NOTE.md`](../contributions/2026-12-08_affine_type_a_maximal_ideals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19268` | **Lemma ID:** `LEM-2026-12-08-333317035`
- **Verification:** **CLEAN PASS** — python -W error verify_affine_type_a_maximal_ideals.py -> CHECKS=650/650, OVERALL: ALL PASS; lean -DwarningAsError=true AffineTypeAMaximalIdeals.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `6709a994a71086189b4acea81d82bf874f11600da9a2dbd67751bbe87477cae3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Complete enumeration over 2 <= n <= 18, 2 <= p <= n+5 verifying Sihai Jin's exact minimal singular generator count s(n,p) = 1_{r<=p-2} + 1_{r>=2} + 2*1_{r=p-1} <= 3 with sharpness iff 3 <= p < n and n === -1 (mod p)
Exact verification of Corollary cor:counter sl_6 at k=-6+4/q (Q_k = E_{2w_3}[3q] (+) E_{3theta}[6q]), sl_8 at k=-8+3/q (generators at degrees 6q and 7q), and sl_3 at k=-3+2/q
Exact Vandermonde determinant det=2 verification of Cartan zero-mode alpha_1^v(0) eigenvalue interpolation (2,1,0) on sl_5 at p=3 and Killing-normalized Sugawara checks alongside 20 Lean 4.36.0 theorems
