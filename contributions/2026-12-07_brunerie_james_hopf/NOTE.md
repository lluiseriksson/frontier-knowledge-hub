# Cycle 1405 — James-Hopf Invariant & Brunerie's Number (-2) in Univalent Foundations

- **arXiv ID**: `2612.07924` (`math.AT`, `cs.LO`)
- **Author**: Pierre Cagne
- **Title**: *The James--Hopf Invariant in Univalent Foundations: Or How Brunerie's Number Is -2, Yet Again*

## Key Mathematical Structure
1. **James Construction & Word Encoding (`\Omega\Sigma X \simeq J(X)`, `lem:enc`, `cor:enc-word`)**: Words `[x_1^{\epsilon_1}, \dots, x_k^{\epsilon_k}]` encode loop concatenations in `\Omega S^2`, and the James-Hopf map `H_\mu : J(X) \to J(X \wedge X)` composes with word-letter summation `\deg : J(S^2) \to K(\mathbb{Z}, 2)` to yield `h([x_1, \dots, x_k]) = \sum_{1 \le i < j \le k} x_i \smile x_j` (`prop:h-word`).
2. **Cartan Concatenation Identity (`rem:cartan`)**: Word concatenation obeys `h(u \cdot v) = h(u) + h(v) + \deg(u) \smile \deg(v)` before passing to homotopy classes, reducing to `h(x :: v) = x \smile \deg(v) + h(v)` at singletons.
3. **Lattice Area Counting & `|\varphi([i_2, i_2])| = 2` (`thm:area`, `thm:count`, `thm:main`)**: On normalized tori `T^2 \to \Omega S^2`, the commutator loop `\bar c` representing `[i_2, i_2]` traces a lattice square enclosing signed area `\pm 1`, whereas the Hopf generator traces a triangle enclosing half that area (`\pm 1/2`), yielding `\pi_3(S^2) \cong \mathbb{Z}`, `|\varphi([i_2, i_2])| = 2`, and `\pi_4(S^3) \cong \mathbb{Z}/2\mathbb{Z}`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, zero float): [verify_brunerie_james_hopf.py](verify_brunerie_james_hopf.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [BrunerieJamesHopf.lean](lean/BrunerieJamesHopf.lean)
