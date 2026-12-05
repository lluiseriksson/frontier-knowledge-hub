# Higher Regulators, Mahler Measure, Fuglede--Kadison Determinants & Karoubi Chern Characters (arXiv:2611.41042)

- **Source:** Christopher Deninger and Thu H\`a Trieu, *Entropy, Mahler measure, operator determinants and Chern characters*, [arXiv:2611.41042](https://arxiv.org/abs/2611.41042).
- **Domain:** Algebraic $K$-Theory & Operator Algebras / Diophantine Geometry

## Core Technical Mechanism
1. **Mahler Measure as Fuglede--Kadison Determinant & Algebraic Entropy (`sec:2`, `eq:5`, `eq:6`):** For any $f \in \mathbb{Z}[t_1^{\pm 1}, \dots, t_d^{\pm 1}]$ nonvanishing on $T^d = (S^1)^d$ (equivalently a unit in $L^1(\mathbb{Z}^d)$ and $\mathcal{N}\mathbb{Z}^d$ by Wiener's theorem), the logarithmic Mahler measure $m(f) = \int_{T^d} \log|f|\,d\mu$ equals both $\log \det_{\mathcal{N}\mathbb{Z}^d}(f)$ and the entropy $h_f$ of the expansive algebraic $\mathbb{Z}^d$-action on $\widehat{\mathbb{Z}\mathbb{Z}^d / (\mathbb{Z}\mathbb{Z}^d)f}$.
2. **Karoubi Relative Chern Character in Degree $1$ (`t2.3`, `t2.4`, `eq:17`):** For any von Neumann algebra $(\mathcal{N}, \tau)$ with finite positive trace, $\log \det_\tau(a) = \operatorname{Re} \tau(\operatorname{ch}_1^{\mathrm{rel}}(\theta^{-1}(a)))$ modulo $2\pi i \tau(K_0(\mathcal{N}))$, expressing $\operatorname{ch}_1^{\mathrm{rel}}([\sigma]) = [-\operatorname{Tr}\int_0^1 \dot{\sigma}\sigma^{-1}dt] \in HC_0(A)$ via the de la Harpe--Skandalis determinant.
3. **Assembly Lift & Higher $K$-Theory Module Product (`t5.1`, `t5.2`, `t5.4`, `eq:29n`):** Lifting the orientation class $[T^d] \in H_d(\mathbb{Z}^d, \mathbb{Z})$ via the assembly map yields $\{T^d\} = \{t_1, \dots, t_d\} \in K_d(R) \to K_d(C^\infty(T^d))$ with $\operatorname{ch}_d^-(\{T^d\}) = \frac{dt_1}{t_1} \wedge \dots \wedge \frac{dt_d}{t_d}$. Equivariance $\operatorname{ch}_{d+1}^{\mathrm{rel}}(\{T^d\}\cdot \tilde{f}) = \operatorname{ch}_d^-(\{T^d\}) \cdot \operatorname{ch}_1^{\mathrm{rel}}(\tilde{f})$ connects $m(f)$ cleanly to $\Delta_{\tau^d}(\{T^d\} \cdot f)$.
4. **Tamme Comparison to Deligne--Beilinson Regulator (`sec:1`, `eq:2`):** Comparing Karoubi's relative Chern character $\operatorname{ch}_{d+1}^{\mathrm{rel}}$ with Beilinson's regulator explains $m(f) = \langle r_{\mathcal{D}}\{f, t_1, \dots, t_d\}, (2\pi i)^{-d}[T^d]\rangle$ in $K_{d+1}(\mathbb{Z}[t_i^{\pm 1}, 1/f])$.

## Files
- `verify_mahler_karoubi_regulator_duality.py`: zero-float exact verification of Hochschild/Connes bicomplex identities ($b^2 = 0$, $B^2 = 0$, $bB + Bb = 0$), antisymmetrization & commutator trace law $\operatorname{Tr}[A,B] = \sum_{i,j}[A_{ij}, B_{ji}]$, Wiener diagonal-dominance unit certificates on $T^d$, and cyclic/Bott/assembly grading indices.
- `MahlerKaroubiRegulatorDuality.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
