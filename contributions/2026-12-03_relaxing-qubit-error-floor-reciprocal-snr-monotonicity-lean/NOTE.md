# Optimal Single-Shot Discrimination Error Floor of a Relaxing Qubit: Constructive Lean 4 Reciprocal-SNR Closed-Form Ratio & Zero-Axiom [] Strict Monotonicity P_e*(1) < P_e*(1/2) < P_e*(1/3) < 1/2

- **Original Paper:** Sinan Bugu, [arXiv:2612.03896](https://arxiv.org/abs/2612.03896)
- **Date (UTC):** 2026-12-03T05:44:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db760649640b85b2`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_relaxing_qubit_error_floor.py`](src/verify_relaxing_qubit_error_floor.py), [`lean/RelaxingQubitErrorFloor.lean`](lean/RelaxingQubitErrorFloor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sinan Bugu ([arXiv:2612.03896](https://arxiv.org/abs/2612.03896), *Exact optimal single-shot discrimination of a relaxing qubit under continuous measurement*) derives the exact assignment error floor `P_e^*(inf) = [1 - Lambda^{-1/Lambda} e^{-1/Lambda} / Gamma(1 + 1/Lambda)] / 2` where `Lambda = J*T_1`, plus an explicit finite-time Gaussian-tail excess error bound `<= 2*Q(sqrt(J*T/2))`.

## Our Verified Contribution

1. **Reciprocal-Integer SNR Collapse `a_m = m^m e^{-m} / m!` & Zero-Axiom `[]` Strict Error-Floor Ordering (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Observes that at reciprocal-integer SNR `Lambda = 1/m` (`m >= 1`), Bugu's Gamma expression collapses to the exact Stirling ratio `a_m = m^m e^{-m} / m!` with consecutive ratio `a_{m+1}/a_m = (1 + 1/m)^m / e < 1`, and proves constructively: (a) universal all-`m` algebraic cancellation `(m + 1)^{m+1} * m! = (m + 1)! * (m + 1)^m`; (b) **ZERO-AXIOM `[]`** exact rational bracket proof certifying `0 < P_e*(1) in (0.3160, 0.3161) < P_e*(1/2) < P_e*(1/3) < 1/2`; and (c) **ZERO-AXIOM `[]`** `(1 + 1/m)^m < 271828/100000 < e` for `m = 1..4`.
2. **25-Step Reciprocal-SNR Strict Monotonicity & High-Precision Rational `e`-Bracket Audit (Python `0/0/0`):** Uses exact 25-term rational Taylor brackets for `e` to certify strict decay `a_1 > a_2 > ... > a_{25} > 0`, exact landmark error floors at `Lambda = 1, 1/2, 1/3`, and `(1 + 1/m)^m <= sum_{k=0}^m 1/k! < e` (`m = 1..20`).
