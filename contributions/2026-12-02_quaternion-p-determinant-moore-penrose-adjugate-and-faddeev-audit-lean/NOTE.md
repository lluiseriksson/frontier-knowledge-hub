# P-Generalized Determinant Moore-Penrose Inverse Over Quaternions: Constructive H(Z) Ring, 2x2 Hermitian Adjugate & Exact 2x2/3x3 H(Q) Penrose Audit

- **Original Paper:** Jiale Gao & Qing-Wen Wang, [arXiv:2612.01799](https://arxiv.org/abs/2612.01799)
- **Date (UTC):** 2026-12-02T22:32:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`537ae1128603b2e7`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_quaternion_pdet_mp.py`](src/verify_quaternion_pdet_mp.py), [`lean/QuaternionPDetMP.lean`](lean/QuaternionPDetMP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiale Gao and Qing-Wen Wang ([arXiv:2612.01799](https://arxiv.org/abs/2612.01799), *P-generalized determinant representation of the Moore-Penrose inverse over quaternions with applications*) establish characteristic-polynomial expansion theorems (`charapolyzhanGdetPTh`) and P-generalized determinantal representations of the Moore-Penrose inverse `A^dag` over the quaternion skew-field `H`.

## Our Verified Contribution

1. **Constructive Quaternion Ring & 2x2 Hermitian P-Determinant Adjugate (Lean 4):** Formalizes non-commutative `H(Z)` multiplication, anti-involution `(p*q)^* = q^* * p^*`, Hermitian norm product `p * p^* = p^* * p = N(p)`, and the exact 2x2 Hermitian adjugate identity `M * adj(M) = (a*d - N(q)) * I_2` for all `a, d : Int`, `q : Quat`.
2. **Zero-Axiom Penrose Equations Certificate (Lean 4):** Certifies ALL FOUR Penrose equations (`A X A = D A`, `X A X = D X`, `(AX)^* = AX`, `(XA)^* = XA`) on BOTH a full-rank non-commutative 2x2 quaternion matrix (`det_P(A^* A) = 5`) and a rank-1 singular 2x2 matrix (`det_P = 0, tr = 8`).
3. **Exact `H(Q)` Characteristic-Polynomial & 3x3 Rank-Deficient Audit (Python `0/0/0`):** Audits 100 quaternion pairs (anti-involution & Euler 4-square norm), Cayley-Hamilton via principal P-minors, and all 4 Penrose equations on 2x2 (ranks 2, 1) and 3x3 (ranks 3, 2) non-commutative quaternion matrices.
