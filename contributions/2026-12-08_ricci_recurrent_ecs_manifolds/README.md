# Ricci-Recurrent ECS Manifolds (`arXiv:2612.11391`)

- **Cycle:** `#1845` | **Contrib:** `#18356` | **Domain:** `math.DG` (Pseudo-Riemannian Geometry)
- **Paper:** *Ricci-recurrent ECS manifolds*, `arXiv:2612.11391`
- **Python Verifier:** [`verify_ricci_recurrent_ecs_manifolds.py`](./verify_ricci_recurrent_ecs_manifolds.py) (`python -W error`, zero-float exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/RicciRecurrentEcsManifolds.lean`](./lean/RicciRecurrentEcsManifolds.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Type-(II) ECS Dimension & Distribution Rank:** Null parallel/Weyl distributions satisfy $\operatorname{rank}\rho \le 2$, projectable Levi-Civita connection along $(\mathcal{D}, \mathcal{L})$, and $\dim M - 2$ leaf fibers over a $3$-dimensional tangent Killing space $Y$ along $\mathcal{D}$ with rank-$2$ submersion $\pi : M \to Y$.
2. **Ricci-Recurrent Rank-1 Curvature Annihilation:** When $\operatorname{rank}\rho \le 1$, any vector $v \in \operatorname{im}\rho$ satisfies $R(v, \cdot, \cdot, \cdot) = 0$, matching rank-1 outer-product Schouten decompositions $\rho = \varepsilon\, \eta \otimes \eta$.
3. **Trace-Free Weyl & Schouten Consistency:** Exact rational verification of algebraic curvature symmetries, first Bianchi identity $R_{ijkl} + R_{iklj} + R_{iljk} = 0$, Kulkarni-Nomizu Schouten contractions, and trace-free Weyl projection across exact Walker/ECS coordinate metrics.
