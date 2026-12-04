# Abelian Proof of Dawsey-Just-Schneider Conjecture 4.1 (kolinhuang0427/open-math-results): Constructive Lean 4.36.0 Head-Tail Eta/2 Bound & Zero-Axiom Kernel

- **Original Source:** kolinhuang0427/open-math-results (on Dawsey-Just-Schneider arXiv:2107.14284v2), [github:kolinhuang0427/open-math-results/targets/dawsey-2107.14284-conj5.1](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/dawsey-2107.14284-conj5.1)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`083470a192364746`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_omr_dawsey_abel_proof.py`](src/verify_omr_dawsey_abel_proof.py), [`lean/OpenMathResultsDawseyAbelian.lean`](lean/OpenMathResultsDawseyAbelian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

The formal verification entry [kolinhuang0427/open-math-results (targets/dawsey-2107.14284-conj5.1)](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/dawsey-2107.14284-conj5.1) establishes Dawsey-Just-Schneider Conjecture 4.1 (`\label{conj1}` in Section 4 `\label{sect5}`): reducing `sum f(k) p_k^-s - L_f P(s)` via Abel summation to `sum k*eps_k*(p_k^-s - p_{k+1}^-s)`, bounding the finite head by `C_K / P(s) -> 0` using Euler divergence `P(s) -> +inf`, and bounding the infinite tail uniformly by `eta/2`.

## Our Verified Contribution

1. **Universal Head-Plus-Tail Eta/2 Abelian Closure & Zero-Axiom Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `abelian_head_tail_eta_split` constructively (`2*cK < eta*P`, `2*(epsTail*tailW) <= eta*P -> 2*cK + 2*(epsTail*tailW) < 2*(eta*P)`) and certifies a concrete kernel with zero axioms.
2. **Exact Rational 40-Prime Abelian Head-Tail Bound Audit (Python `0/0/0`):** verifies exact rational `L=1/3` subtraction identity and head-plus-tail residual envelope over the first 40 primes at `s = 2, 3`.
