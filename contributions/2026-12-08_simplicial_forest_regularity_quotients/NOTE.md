# Regularity, Linear Quotients, and Codimension-One Counterexamples for Powers of Facet Ideals of Simplicial Forests (Cycle #1484)

- **Source paper:** `arXiv:2612.07297` (*Regularity and Linear Quotients of Powers of Facet Ideals of Simplicial Forests*, Mohammed Rafiq Namiq)
- **Verification suite:** [verify_simplicial_forest_regularity.py](verify_simplicial_forest_regularity.py) (exact `fractions.Fraction` / combinatorics / Takayama–Koszul nerve, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [SimplicialForestRegularity.lean](lean/SimplicialForestRegularity.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For a finite nonempty simplicial forest $\Delta$ on $n$ vertices with largest facet size $D = \max_{F \in \mathcal{F}} |F|$, facet ideal $I = I(\Delta) \subseteq \mathbb{K}[x_v : v \in V]$, and regularity $r = \operatorname{reg} I$:

1. **Normal Equality & Uniform Linear Regularity Ceiling (Theorem 1):**
   Over every field $\mathbb{K}$ and exponent $s \ge 1$,
   $$I^s = \overline{I^s} = I^{(s)}, \qquad \operatorname{reg} I^s = \operatorname{reg} I^{(s)} \le sD + \min\{s, n+1\}(r - D) \le s r,$$
   with $\operatorname{reg} I^s = sr$ for all $s \ge 1$ (equivalently infinitely many $s$ or a single $s \ge n+2$) iff $I$ admits a degree resolution ($r = D$).

2. **Deletion Colon Reduction & Six-Fold Linear Quotient Equivalence (Theorem 5.1, Corollary 5.2, Proposition 5.3, Eq. 6):**
   For a variable $x$ and monomial $f = xg \notin J$, $\operatorname{reg}(J + (f)) = \max\{\operatorname{reg} J, \deg f + \rho(J : f)\}$. Componentwise linearity of $I$ is equivalent across ordinary and symbolic powers $I^s = I^{(s)}$ to having linear quotients for every (equivalently some) $s \ge 1$. Moreover, both ordinary and symbolic powers of the vertex cover ideal $J(\Delta) = \bigcap_{F \in \mathcal{F}} \mathfrak{p}_F$ coincide and possess linear quotients via nest-point lexicographic exchange.

3. **Explicit Counterexample Family Disproving Kumar–Kumar's Bound (Example 6.2) & Square Equality (Example 6.1):**
   - **Example 6.2 ($D \ge 3$):** A 10-facet, 12-vertex pure 2-dimensional simplicial tree connected in codimension one ($ap_1q_1, aup_1, bp_2q_2, bvp_2, abu, abv, abc, acw, cwp_3, cp_3q_3$) satisfies nested leaf order and ridge connectivity, yields exact colon quotients $Q_1, Q_3$ fixing $\operatorname{reg} I_3 = 5$, and generates a Koszul upper-complex union $K_0 \cup K_1$ with $C_3$-nerve intersection $\widetilde{H}_2(K_0 \cup K_1) \neq 0$ at $\gamma_s = (abc)^s \prod_{i=1}^3 p_i q_i$. Adjoining $D-3$ common vertices produces $\operatorname{reg} I_D = D + 2$ and $\operatorname{reg} I_D^s \ge Ds + 3 > Ds + 2 = (s-1)D + \operatorname{reg} I_D$ for every $D \ge 3$ and $s \ge 2$.
   - **Example 6.1:** The 5-facet non-pure forest ($acd, aef, bgh, bij, ab$) achieves exact square saturation $\operatorname{reg} I^2 = 8 = 2\operatorname{reg} I$ without a degree resolution ($D = 3 < r = 4$) via 8 minimal vertex covers $\{a, u, v\}, \{b, u, v\}$ and localized Alexander duality in index $10 - 4 - 2 = 4$.
