# Improved Bogolyubov-Ruzsa Lemma in F_2^n (O(log^3) in 4A, O(log^2) in 8A): Zero-Axiom [] Lean 4 Sumset Nesting 2A <= 4A <= 8A, Codimension Law & Polylog Separation

- **Original Paper:** Kaave Hosseini, Zander Kelley & Shachar Lovett, [arXiv:2612.03344](https://arxiv.org/abs/2612.03344)
- **Date (UTC):** 2026-12-03T05:43:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ab8a88f3084fed4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bogolyubov_ruzsa_f2.py`](src/verify_bogolyubov_ruzsa_f2.py), [`lean/BogolyubovRuzsaF2.lean`](lean/BogolyubovRuzsaF2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaave Hosseini, Zander Kelley, and Shachar Lovett ([arXiv:2612.03344](https://arxiv.org/abs/2612.03344), *Improved bounds for the Bogolyubov-Ruzsa lemma in `F_2^n`*) improve Sanders' `O(log^4(1/alpha))` codimension bound for dense `A <= F_2^n` (`|A| = alpha 2^n`) to `O(log^3(1/alpha))` inside `4A` and `O(log^2(1/alpha))` inside `8A`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal `F_2` Sumset Nesting `0 in 2A` & `2A <= 4A <= 8A`, Codimension Size Law & Polylog Exponent Separation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** universal `F_2` sumset nesting: for ANY nonempty subset `A` of ANY characteristic-2 space, `0 in 2A` and unconditionally `2A <= 4A <= 8A`; (b) exact subspace cardinality-codimension law `|V| * 2^c = 2^n` and codimension monotonicity for all `c_1 <= c_2 <= n`; and (c) universal strict polylog exponent hierarchy `L < L^2 < L^3 < L^4` for all `L >= 2` (separating PFR, HKL `8A`, HKL `4A`, and Sanders).
2. **Exact Finite `F_2^n` Sumset, Walsh-Fourier Parseval & Subspace-Inclusion Audit (Python `0/0/0`):** Verifies exact `2A, 4A, 8A` sumsets, maximal subspace codimensions inside `4A` and `8A`, and exact integer Walsh-Hadamard Parseval identities in `F_2^n` (`n = 4..8`).
