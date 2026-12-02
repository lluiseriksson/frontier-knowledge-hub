# Skorobogatov's Conjecture for Split Kummer Surfaces (`arXiv:2612.02165`, §8): Rubin–Silverberg Genus-5 Curve, Three Orthogonal Degree-4 Morphisms & Exact Discriminant `2^90 * 3^46`

- **Original Paper:** Alexandros Konstantinou, Giorgio Navone & Harry Spencer, *"Skorobogatov's conjecture for split Kummer surfaces"*, [arXiv:2612.02165](https://arxiv.org/abs/2612.02165) (2026), Section 8 (*"An example with complex multiplication"*, building on Rubin & Silverberg 2001, Theorem 4.5).
- **Attribution & Scope:** Theorem `thm:cm_example` (for $E/\mathbb{Q}: y^2 = x^3 - x$, $\mathrm{Kum}(E \times E)(\mathbb{Q})$ is dense in $\mathrm{Kum}(E \times E)(\mathbb{Q}_p)$ for EVERY prime $p$) and the Section 8 lemmas (`lem:rs_curve`, `lem:rs_quotients`, `lem:rs_degree_pairing`, `lem:rs_H2`) are due to Konstantinou, Navone & Spencer (`arXiv:2612.02165`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of all polynomial, morphism, 2-torsion, and orthogonal degree-pairing identities in Section 8, paired with a first-principles zero-float pure-`ℤ` Bareiss Sylvester computation of the 50-digit discriminant $\mathrm{Disc}(g) = 2^{90} 3^{46}$ and `384` exact finite-field morphism audits over $\mathbb{F}_5, \dots, \mathbb{F}_{19}$.

## Verified Results

1. **Factorization, Symmetries & Exact 50-Digit Discriminant (`lem:rs_curve`):**
   - `rs_factorization_and_symmetries` (Lean 4): proves $g(t) = 6(t^{12} - 33 t^8 - 33 t^4 + 1) = 6 A_0(t) A_1(t) A_{-1}(t)$ with $A_0 = t^4 - 6t^2 + 1$, $A_1 = t^4 + 1$, $A_{-1} = t^4 + 6t^2 + 1$, and evenness $g(-t) = g(t)$.
   - Exact $23 \times 23$ Bareiss Sylvester resultant in pure-`ℤ` Python certifies $\mathrm{Disc}(g) = 2^{90} 3^{46}$ (`50` decimal digits) and factor discriminants $\mathrm{Disc}(A_0) = \mathrm{Disc}(A_{-1}) = 2^{14}$, $\mathrm{Disc}(A_1) = 2^8$, confirming good reduction of the genus-5 curve $C: w^2 = g(t)$ at EVERY prime $p > 3$.
2. **Three Degree-4 Morphisms $\phi_1, \phi_2, \phi_3 : C_d \to E_d$ (`lem:rs_quotients`):**
   - `rs_three_quotient_morphisms_cleared` (Lean 4): proves the cleared-denominator elliptic identities identically over `Int` for all three covers:
     $$3\bigl(9(t^2+1)^4 A_0 - A_0^3\bigr) = 4 g(t),\quad 3\bigl(9(t^2-1)^4 A_{-1} - A_{-1}^3\bigr) = 4 g(t),\quad 6\bigl(A_1^3 - 36 t^4 A_1\bigr) = g(t).$$
3. **Exact 2-Torsion Factorizations (`lem:rs_H2`):**
   - `rs_2torsion_factorizations` (Lean 4): proves that for each $l \in \{1, 2, 3\}$, the three functions $x(\phi_l)$, $x(\phi_l) - 1$, $x(\phi_l) + 1$ permute $\{A_0, A_1, A_{-1}\}$ up to explicit constant multiples of squares (`-4`, `2`, `1`), underlying the $(\mathbb{Z}/2\mathbb{Z})^2$ kernel bijection.
4. **Orthogonal Degree Pairing (`lem:rs_degree_pairing`):**
   - `rs_orthogonal_degree_pairing` (Lean 4): proves that degree-preserving involutions $\tau, \sigma$ acting by $(+, +, -)$ and $(+, -, +)$ force $\langle \phi_i, \phi_j \rangle = 4 \delta_{ij}$ and $\deg(a_1 \phi_1 + a_2 \phi_2 + a_3 \phi_3) = 4(a_1^2 + a_2^2 + a_3^2)$.
5. **Finite-Field Sanity Audit:** `384` exact point-map checks on quadratic twists $C_d(\mathbb{F}_p) \to E_d(\mathbb{F}_p)$ for $p \in \{5, 7, 11, 13, 17, 19\}$.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: 5b9514a6ae66f610`):**
  ```bash
  python -W error src/verify_kummer_rubin_silverberg.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/KummerRubinSilverberg.lean
  ```
