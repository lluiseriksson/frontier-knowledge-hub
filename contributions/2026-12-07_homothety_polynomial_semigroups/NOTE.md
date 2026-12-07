# Cycle 1421 — Semigroups of Homotheties, Monomials, and Polynomials

- **arXiv ID**: `2612.06467` (`math.NT`, `math.DS`)
- **Author**: Wade Hindes
- **Title**: *Semigroups of homotheties, monomials, and polynomials under composition*

## Key Mathematical Structure
1. **Free Semigroups of Homotheties (`thm:free+homotheties`)**: For `r \ge 2` homotheties `A_i(u) = P_i + \rho_i(u - P_i)` with affinely independent centers over an ordered field, `\rho_i > 0` and `\rho_i^{-1} + \rho_j^{-1} \le 1` (`i \neq j`) force `\langle A_1, \dots, A_r \rangle` to be free of rank `r` (equivalently uniform `|\rho_i| < 1` or `> 1` at a non-archimedean place).
2. **Relative Leading-Coefficient Independence (`thm:intro+lt+free`, `rmk:intro+lt+free`)**: Polynomials `f_i` (`d_i = \deg f_i \ge 2`, leading coefficient `c_i`) generate a free semigroup of rank `r` whenever `c_1^{t_1}\cdots c_r^{t_r} = 1 \land \sum t_i (d_i - 1) = 0 \implies t = 0`, allowing multiplicatively dependent coefficients such as `\langle 2z^2 + 1, 4z^2 + z \rangle`.
3. **Free Products of Commutative Monomial Semigroups (`thm:partially+commutative+monomials`)**: Over `K = \mathbb{Q}`, `\langle 2^{59}z^{60}, 2^{89}z^{90}, 3^{59}z^{60}, 3^{89}z^{90}, 3^{149}z^{150} \rangle \cong \mathcal{A}(2) * \mathcal{A}(3)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`Fraction` harmonic ratio condition, degree/leading-coeff independence, `A(2)*A(3)` checks, zero float): [verify_homothety_polynomial_semigroups.py](verify_homothety_polynomial_semigroups.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [HomothetyPolynomialSemigroups.lean](lean/HomothetyPolynomialSemigroups.lean)
