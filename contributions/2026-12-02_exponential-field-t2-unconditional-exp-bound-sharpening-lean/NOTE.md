# Universal Theory of the Real Exponential Field T_2: 100% Zero-Axiom Lean 4 Proof of Local Bounds & Unconditional Sharpening of Corollary exp(n) < 5^n down to (2304/841)^n < 3^n

- **Original Paper:** Konstantin Kovalyov, [arXiv:2612.01938](https://arxiv.org/abs/2612.01938)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c26dbb70cc33d06`), Lean 4.36.0 `4/4` (**4/4 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_exponential_field_t2_bounds.py`](src/verify_exponential_field_t2_bounds.py), [`lean/ExponentialFieldT2Bounds.lean`](lean/ExponentialFieldT2Bounds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Konstantin Kovalyov ([arXiv:2612.01938](https://arxiv.org/abs/2612.01938), *On a fragment of the universal theory of the real exponential field and `x^y`-integer parts of its models*) proves `Lemma lemma_ineq_for_exp_in_T_2` (`|exp(x) - 1| <= 2|x|` on `(-1/2, 1/2)`) and `Corollary corollary_on_exp(1)` (`T_2 |- exp(n) < 5^n` for all `n >= 1`) inside the ordered exponential field theory `T_2` (`exp(x) >= E_{2n+1}(x)` for odd `2n+1`).

## Our Verified Contribution

1. **100% Zero-Axiom (`4/4 []`) Unconditional Sharpenings of BOTH `lemma_ineq_for_exp_in_T_2` & `corollary_on_exp(1)` (Lean 4):** Over EVERY abstract `T_2` ordered exponential field model, proves with **ZERO axioms (`[]`)**:
   - Core laws (`exp(x) > 0`, strict monotonicity, `(1 - x) exp(x) <= 1`),
   - `lemma_ineq_for_exp_in_T_2` on `[0, 1/2]` AND a **factor-2 negative-half sharpening** `0 <= 1 - exp(x) <= -x` for ALL `x <= 0` (even without the `-1/2` cutoff!),
   - **UNCONDITIONAL `E_1` sharpening** of `corollary_on_exp(1)`: `exp(1) <= 4` => `exp(n) <= 4^n < 5^n` for ALL `n >= 1` using ONLY `E_1`,
   - **UNCONDITIONAL `E_3` sharpening**: `48 exp(-1/2) >= 29` => **`841 * exp(1) <= 2304` (`exp(1) < 2.74 < 3`)** => **`841^n * exp(n) <= 2304^n`** and **`exp(n) < 3^n`** for ALL `n >= 1` purely inside `T_2`!
2. **Exact Rational Taylor Tower & Generalized Bernoulli Audit (Python `0/0/0`):** Audits the strictly decreasing `T_2` upper-bound tower across 6 odd degrees (`1..11`), `199` local bounds on `(-1/2, 1/2)`, and `177` generalized Bernoulli polynomial checks (`proposition_generalized_Bernoulli_small_y`).
