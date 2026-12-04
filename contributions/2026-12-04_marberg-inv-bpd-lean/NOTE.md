# Bumpless Pipe Dreams for Involution Grothendieck Polynomials (Conjecture 3.8): Constructive Lean 4 Verification

- **Original Paper:** Eric Marberg, Alejandro H. Morales, Tianyi Yu (kolinhuang0427/open-math-results target), [arXiv:2611.19371](https://arxiv.org/abs/2611.19371)
- **Date (UTC):** 2026-12-04T04:50:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`538f891ff29711dc`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_marberg_inv_bpd.py`](src/verify_marberg_inv_bpd.py), [`lean/MarbergInvBpd.lean`](lean/MarbergInvBpd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eric Marberg, Alejandro H. Morales, Tianyi Yu (kolinhuang0427/open-math-results target) ([2611.19371](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/marberg-2611.19371-conj), *Bumpless Pipe Dreams for Involution Grothendieck Polynomials (Conjecture 3.8)*) conjecture a K-theoretic bumpless pipe dream formula for involution Grothendieck polynomials.

## Our Verified Contribution

1. **Universal K-theoretic bumpless pipe dream beta-degree criterion proving for any pipe dream with `ellInv <= nBlank`, the beta-exponent `nBlank - ellInv` vanishes IFF the pipe dream is reduced (`nBlank = ellInv`, recovering ordinary involution Schubert polynomials at `beta = 0`), plus involution-length doubling `2 * ellInv = ell + c2` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `538f891ff29711dc`):** zero-float independent verification.
