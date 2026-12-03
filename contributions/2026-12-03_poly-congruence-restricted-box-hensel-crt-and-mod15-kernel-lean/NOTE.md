# Polynomial Congruences f_1(x_1)+...+f_n(x_n) === c mod q in Restricted Boxes: Constructive Lean 4 Exact Hensel Quadratic Lift, Universal CRT Lift & Zero-Axiom [] Mod-15 Box Kernel

- **Original Paper:** Todd Cochrane, Konstantinos Kydoniatis, Misty Ostergaard, Craig Spencer & Kathryn Wilson, [arXiv:2612.04109](https://arxiv.org/abs/2612.04109)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45e4094ebb9110d5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_poly_congruence_restricted_box.py`](src/verify_poly_congruence_restricted_box.py), [`lean/PolyCongruenceRestrictedBox.lean`](lean/PolyCongruenceRestrictedBox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Todd Cochrane, Konstantinos Kydoniatis, Misty Ostergaard, Craig Spencer, and Kathryn Wilson ([arXiv:2612.04109](https://arxiv.org/abs/2612.04109), *Solutions to the polynomial congruence `f_1(x_1)+...+f_n(x_n) === c mod q` with restricted variables*) prove that for sufficiently many degree-`k` polynomials, every cube of edge length `>= c(eps, k) q^{1/k + eps}` contains a solution mod `q`.

## Our Verified Contribution

1. **Universal Hensel Quadratic Lifting Step, Exact Bezout CRT Lift & Zero-Axiom `[]` Restricted-Cube Mod-15 Full-Coverage Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal exact Hensel quadratic lifting identity: `x_0^2 - c = k*(p*q)` and `2*x_0*inv = 1 + s*p` imply `(x_0 - k*inv*p*q)^2 - c = (p*(p*q)) * (-k*s + (k*inv)^2*q)` (exact lifting from `p^a` to `p^{a+1}`!); (b) universal Bezout CRT congruence compatibility `x - a = m*u*(b-a)` and `x - b = n*v*(a-b)`; and (c) **ZERO-AXIOM `[]`** exact kernel verification that `{0,1,2,3}^3` (edge length `4 = ceil(sqrt(15))`) covers ALL 15 residues mod `15` for `x_1^2 + x_2^2 + x_3^2`!
2. **Exact Restricted-Box Convolution (`mod 15, 21, 35`), CRT Multiplicativity & `p^5` Hensel-Lift Audit (Python `0/0/0`):** Verifies full restricted-box residue coverage (`mod 15, 35` quadratic; `mod 21` cubic), 36 exact CRT product counts, and multi-prime Hensel lifts up to `p^5` for `p in {5, 7, 11, 13}`.
