# Cycle 1425 — Subrings of $\mathbb{Z}^n$ of Prime-Power Index & Modular Forms

- **arXiv ID**: `2612.06372` (`math.NT`)
- **Author**: Anwesh Ray
- **Title**: *Subrings of prime-power index and modular forms*

## Key Mathematical Structure
1. **Liu's Irreducible Decomposition Convolution (`lem:direct-lattice-reduction`, `sec:comparison`)**: Counting finite-index subrings `f_n(p^e)` of `\mathbb{Z}^n` reduces recursively to irreducible subrings `g_j(p^i)` via
   `f_n(p^e) = \sum_{j=1}^n \binom{n - 1}{j - 1} \sum_{i=0}^e g_j(p^i) f_{n - j}(p^{e - i})`.
2. **Hermite Normal Form & Diagonal Compositions (`thm:total-main`, `thm:main`)**: Subrings of index `p^e` correspond to upper-triangular Hermite normal form matrices whose diagonal entries `(p^{\alpha_1}, \dots, p^{\alpha_{n-1}}, 1)` form compositions `\alpha \models e`, closed under identity containment and coordinatewise column products modulo lattice span.
3. **Non-Polynomiality Obstruction at `(n, e) = (10, 17)` (`cor:nonuniform-local-zeta`)**: With composition `\alpha_0 = (3, 3, 2, 2, 2, 2, 1, 1, 1)` of sum `17` and length `9`, neither `g_{\alpha_0}(p)`, `g_{10}(p^{17})`, nor `f_{10}(p^{17})` is polynomial in `p`, refuting rationality of the uniform local zeta function `\zeta^R_{\mathbb{Z}^{10}, p}(s)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (HNF matrix enumeration for `Z^2, Z^3`, Liu convolution identity, and `alpha_0` composition check, zero float): [verify_subring_hnf_zeta_polynomiality.py](verify_subring_hnf_zeta_polynomiality.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [SubringHNFZetaPolynomiality.lean](lean/SubringHNFZetaPolynomiality.lean)
