# Equivariant Coarse Green--Julg Theorem for Non-Cocompact Proper Actions (arXiv:2611.13924)

- **Source:** Qin Wang and Chen Zhang, *An Equivariant Coarse Green--Julg Theorem for Proper Actions*, [arXiv:2611.13924](https://arxiv.org/abs/2611.13924).
- **Domain:** Operator Algebras & Coarse Geometry / Baum--Connes Conjecture

## Core Technical Mechanism
1. **Equivariant Coarse Green--Julg Isomorphism (`main theorem`):** Let $\Gamma$ act properly and isometrically on a bounded-geometry discrete metric space $X$ with equivariant bounded geometry. For every $(\Gamma, X)$-controlled proper $C^*$-algebra $\mathcal{A}$, the evaluation-at-zero homomorphism on equivariant localization and Roe algebras
   $$e_*^{\mathcal{A}}: \lim_{d\to\infty} K_*\!\left(C_L^*(P_d(X), \mathcal{A})^\Gamma\right) \xrightarrow{\;\sim\;} \lim_{d\to\infty} K_*\!\left(C^*(P_d(X), \mathcal{A})^\Gamma\right)$$
   is an isomorphism, extending Guo--Wang--Luo--Zhang from cocompact left actions to non-cocompact proper actions via finite-stabilizer local gluing and Mayer--Vietoris.
2. **Equivariant Bounded Geometry Dichotomy (`def:equiv-bdd-geom`, `rem:equivariant-bounded-geometry`):** $\#\{\gamma \in \Gamma : B(\gamma x, r) \cap B(x, r) \neq \emptyset\} < N_r$ holds uniformly iff $X$ has bounded geometry ($|B(x, 2R)| \le C_{2R}$) and point stabilizers are uniformly bounded ($\#\Gamma_x < N$), since orbit intersections give the tight bound $N_{R} \le C_{2R} \cdot N$ (with $\#\Gamma_x = 1$ for torsion-free $\Gamma$).
3. **Coarse Hilbert--Clifford Controlled Algebra $\mathcal{A}(H)$ (`def:proper-Gamma-X-algebra`, `ex:Hilbert-Space-Algebra`):** Augmenting an equivariant coarse embedding $f_0: X \to H_0$ via $f(x) = (f_0(x), \delta_x) \in H_0 \oplus \ell^2(X; \mathbb{R})$ separates distinct vertices by $\|f(x) - f(y)\|^2 = \|f_0(x) - f_0(y)\|^2 + 2 \ge 2$, ensuring proper affine isometric action on $Y = H \times [0, \infty)$ under the weak topology determined by $\|v-w\|^2 + t^2 - (\|v\|^2 + t^2) = \|w\|^2 - 2\langle v, w \rangle$.
4. **Coherent Open Cover Disjointness (`eq` `ex:Hilbert-Space-Algebra`):** Defining $O_{x, r} = \{(v, t) \in Y : \|v - f(x)\|^2 + t^2 < r^2\}$ and separation control $\rho_-(r) = \frac{1}{2}\rho_{f,-}(2r)$ guarantees $O_{x_1, \rho_-(r)} \cap O_{x_2, \rho_-(r)} = \emptyset$ whenever $d(x_1, x_2) > 2r$, and $O_{x_1, r} \subseteq O_{x_2, \rho_+(d(x_1,x_2)) + r}$ cleanly.

## Files
- `verify_equivariant_coarse_green_julg.py`: zero-float exact rational/vector verification of the stabilizer-cardinality vs ball-overlap bound $N_R \le C_{2R} \cdot N$, distinct-vertex $\ell^2$-separation $\|f(x)-f(y)\|^2 \ge 2$, triangle-inequality disjointness $O_{x_1,\rho_-(r)} \cap O_{x_2,\rho_-(r)} = \emptyset$ and nesting bounds, and proper compact-ball norm estimate $\|\gamma\cdot 0\| \le 2R$.
- `EquivariantCoarseGreenJulg.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
