# Prime Factor Multiplicities in Determinantial Modules: Constructive Lean 4 Unitriangular Recursion, PBW Multiplicity Uniqueness & Zero-Axiom 4-Node KF Cert

- **Original Paper:** Yingjin Bi, [arXiv:2612.00867](https://arxiv.org/abs/2612.00867)
- **Date (UTC):** 2026-12-03T00:52:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f3c0eb434e7d1fd`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_determinantial_prime_mult.py`](src/verify_determinantial_prime_mult.py), [`lean/DeterminantialPrimeMult.lean`](lean/DeterminantialPrimeMult.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingjin Bi ([arXiv:2612.00867](https://arxiv.org/abs/2612.00867), *Prime Factor Multiplicities in Determinantial Modules*) determines PBW parameters of prime factors via the nonnegative strictly upper-triangular recursion `H_k = e_k + sum_{j<k} c_{jk} H_j` (`Theorem thm:intro-parameters`, `eq:intro-recursion`) and recovers prime-factor multiplicities uniquely (`Theorem thm:intro-multiplicities`).

## Our Verified Contribution

1. **Constructive Unitriangular Recursion & PBW Multiplicity Uniqueness Engine (Lean 4):** Defines `recH` via pure structural table recursion for ANY nonnegative matrix `c : Nat -> Nat -> Nat`, proves `eq:intro-recursion`, exact upper-triangular support (`i > k => H(k,i) = 0`), unit diagonal (`H(k,k) = 1`), and **uniqueness of prime-factor multiplicities** (`thm:intro-multiplicities`: equal PBW sums imply `m1(k) = m2(k)` for ALL `k < n`), PLUS certifies an explicit 4-node positive KF recursion with **ZERO axioms (`[]`)**!
2. **15-Matrix KF Recursion & 60-Case Exact PBW Recovery Audit (Python `0/0/0`):** Audits `15` matrices (sizes `3..8`) confirming `(I - C^T) H = H (I - C^T) = I` and `60` exact PBW multiplicity recoveries & additivity.
