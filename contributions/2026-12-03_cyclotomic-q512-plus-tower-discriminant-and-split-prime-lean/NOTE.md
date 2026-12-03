# Class Number 1 of Q(zeta_{512})^+: Constructive Lean 4 Universal 2-Power Real Cyclotomic Tower Laws & 2 Zero-Axiom [] Q(zeta_{512})^+ Discriminant 2^1023, First Split Prime 3583 & Eisenstein Kernels

- **Original Paper:** Jon Grantham & Michael J. Smith, [arXiv:2612.04342](https://arxiv.org/abs/2612.04342)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`921d82aca9c5c836`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cyclotomic_q512_class_number.py`](src/verify_cyclotomic_q512_class_number.py), [`lean/CyclotomicQ512ClassNumber.lean`](lean/CyclotomicQ512ClassNumber.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jon Grantham and Michael J. Smith ([arXiv:2612.04342](https://arxiv.org/abs/2612.04342), *The class number of `Q(zeta_{512})^+`*) prove unconditionally that the degree-128 maximal real cyclotomic field `Q(zeta_{512})^+` has class number `h^+ = 1`, combining Friedman's regulator lower bound with Fukuda-Komatsu prime exclusion.

## Our Verified Contribution

1. **Universal `Q(zeta_{2^k})^+` Tower Doubling Laws & 2 Zero-Axiom `[]` `Q(zeta_{512})^+` / Split-Prime / Eisenstein Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal degree doubling `d(k+1) = 2*d(k)` and 2-adic discriminant recursion `E(k+1) = 2*E(k) + 2*d(k) + 1` for EVERY `k >= 3`; (b) **ZERO-AXIOM `[]`** exact verification of `deg(Q(zeta_{512})^+) = 128`, `disc = 2^{1023}`, and exhaustive proof that `p = 3583 = 7*512 - 1` is the SMALLEST prime splitting completely in `Q(zeta_{512})^+`; and (c) **ZERO-AXIOM `[]`** Chebyshev-nesting kernel for the Eisenstein-at-2 minimal polynomials `m_3, m_4, m_5` of `2*cos(2*pi/2^k)`.
2. **Exact Sylvester-Resultant Discriminants (`2^3, 2^{11}, 2^{31}`) & `p = 2` Eisenstein Tower Audit (Python `0/0/0`):** Verifies Bareiss-determinant Sylvester discriminants of `m_3, m_4, m_5`, Eisenstein irreducibility for `k = 3..7`, and first 5 completely split primes `[3583, 5119, 6143, 7681, 8191]`.
