# Cycle #551 — Pairing Powers of Pythagorean Pairs II

- **arXiv:** [`2611.34902`](https://arxiv.org/abs/2611.34902) ([math.NT])
- **Authors:** Lorenz Halbeisen, Norbert Hungerbühler (ETH Zürich), Arman Shamsi Zargar (University of Mohaghegh Ardabili)
- **Domain:** Number Theory / Diophantine Equations / Elliptic Curves
- **Slug:** `pythapotent_hl_pairs_elliptic`

## Paper Summary & Audit Notes

Halbeisen, Hungerbühler & Zargar study **hypotenuse-leg pairs** (**hl-pairs**) $(c, d) \in \mathbb{Z}_{>0}^2$ with $c^2 - d^2 = e^2 > 0$, calling $(c, d)$ a **pythapotent hl-pair of degree $h$** when there exists a non-proportional Pythagorean pair $(k, l)$ ($k^2 + l^2 = \square$, $(k, l) \not\sim (d, e)$) such that $(c^h k)^2 - (d^h l)^2 = \square \ne 0$:

1. **Elliptic Curve Characterization & Torsion $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ (`Prop. 1`, `Thm. 1`):**
   - Assigns $\Gamma_{c^h, d^h} : y^2 = x(x + c^{2h})(x - d^{2h})$. Using Fermat's theorem ($x^4 - y^4 = z^2$ has no positive integer solution) and Darmon–Merel ($c^{2h} + d^{2h} = z^2$ for $\gcd(c, d) = 1$, $h \ge 2$), proves $c^{2h} + d^{2h} \ne \square$, eliminating order-4 points, while Euler's $x^4 + x^2 y^2 + y^4 = z^2$ eliminates order-3 points (`Prop. 1`), leaving torsion isomorphic to $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
   - Non-torsion $\mathbb{Q}$-points $P = (x_1, y_1)$ map explicitly to valid pairs $k = x_1^2 + c^{2h} d^{2h}$, $l = 2 c^h y_1$ (`Lem. 2`) with converse point recovery $R = (c^{2h} k^2 / l^2, c^{2h} k j w / l^3)$ (`Lem. 3`), proving infinitely many non-proportional pairs iff $\operatorname{rank}(\Gamma_{c^h, d^h}(\mathbb{Q})) > 0$.
2. **Universal Constructions for $h = 1, 3$ (`Cor. 1`, `Cor. 2`) & Conditional $h = 2$ (`Cor. 3`):**
   - **$h = 1$:** Every hl-pair yields $(k, l) = (d^4 + d^2 e^2 + e^4, 2 c^2 d e)$ with $k^2 + l^2 = (c^4 + d^2 e^2)^2$ and $(ck)^2 - (dl)^2 = (c(e^4 + d^2 e^2 - d^4))^2$. (Also parametric in $(m,n)$: $k = m^8 + 14 m^4 n^4 + n^8$, $l = 4mn(m^4 - n^4)(m^2 + n^2)$.)
   - **$h = 3$:** Every hl-pair yields $(k, l) = (d^2, 2ce)$ with $k^2 + l^2 = (2c^2 - d^2)^2$ and $(c^3 k)^2 - (d^3 l)^2 = (d^2(c^3 - 2cd^2))^2$.
   - **$h = 2$:** Condition $c^2 + \varepsilon c d + d^2 = q^2$ ($\varepsilon \in \{1, -1\}$) gives $(k, l) = (d(c^2 + d^2), 2ceq)$ — satisfied by $(5, 3)$ via $(51, 140)$, whereas $\Gamma_{5^2, 4^2}$ has rank $0$.
3. **High-Degree Examples Verified (`Sec. 4`):** Exact integer checks including $(5, 3)$ for $h = 1..5$ and $(5, 4)$ for $h = 1, 3, 4, 5$ (33-digit $k, l$!) and $h = 7$.

## Verification Artifacts

- [`PythapotentHlPairsElliptic.lean`](PythapotentHlPairsElliptic.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) verifying universal algebraic identities for `Cor. 1`, `Cor. 2`, `Cor. 3`, `Lem. 2` (`eq:kl`), parametric $(m,n)$ identities, and concrete witnesses up to `h = 5, 7`.
- [`verify_pythapotent_hl_pairs_elliptic.py`](verify_pythapotent_hl_pairs_elliptic.py): Pure-stdlib exact `int`/`Fraction` verifier (`python3 -W error`, zero floats) testing elliptic curve group duplication (`eq:dup`), bidirectional maps `Lem. 2`/`Lem. 3`, universal $(c,d)$ & $(m,n)$ families, crossed `Rmk. 1` symmetry, and every numerical example including the 33-digit $h = 5$ and $h = 7$ $(5,4)$ witnesses.
