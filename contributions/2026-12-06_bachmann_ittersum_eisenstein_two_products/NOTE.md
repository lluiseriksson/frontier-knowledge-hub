# Elementary Proof that Modular Forms Are Spanned by Pairs of Eisenstein Series (`arXiv:2611.36045`, Cycle #1065)

- **Paper:** *An elementary proof that the space of modular forms is spanned by products of at most two Eisenstein series*, Henrik Bachmann and Jan-Willem M. van Ittersum (`arXiv:2611.36045`).
- **Core Results:**
  1. **Polynomial Reformulation:** Defining $c_2 = \frac{A}{5}$, $c_3 = \frac{B}{7}$, and $c_n = \frac{3}{(n-3)(2n+1)} \sum_{a+b=n, a,b \ge 2} c_a c_b$ gives $c_n(30 G_4, 70 G_6) = 2(2n-1) G_{2n}$, and $\wp_{A,B}'^2 = 4(\wp_{A,B}^3 - A \wp_{A,B} - B)$.
  2. **2-Integral Power-Sum Congruence (Prop. 2):** The normalized polynomials $\tilde{c}_n \in \mathbb{Z}_{(2)}[A, B]$ satisfy $\tilde{c}_n \equiv p_n \pmod{2 \mathbb{Z}_{(2)}[A, B]}$, where $p_n = e_1^n + e_2^n + e_3^n$ for the roots of $u^3 - A u - B$.
  3. **Hecke Substitution Operator:** $\mathcal{T}(P) = \frac{1}{2}\sum_e P(15e^2 - 4A, 2e(11e^2 - 4A))$ acts as a degree-preserving linear operator with exact eigenvector $\mathcal{T}(c_n) = (1 + 2^{2n-1}) c_n$.
  4. **Spanning Theorem (Thm. 1):** Without Rankin's method or Eichler-Shimura, $\mathbb{Q}[A, B]_n = \operatorname{span}_\mathbb{Q}\{c_a c_{n-a} : 2 \le a \le n-2\}$, so $G_a G_b G_c \in \operatorname{span}_\mathbb{Q}\{G_r G_s\}$ cleanly extends even to formal Eisenstein series $\mathcal{G}^f$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_bachmann_ittersum_eisenstein_two_products.py`) + 20-theorem constructive Lean 4.36.0 proof (`BachmannIttersumEisensteinTwoProducts.lean`, `0 Classical.choice`, `0 sorry`).
