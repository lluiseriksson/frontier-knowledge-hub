# Rigid Hilbert Bundles and Modules (arXiv:2612.11067)

- **Source:** Alexandru Chirvasitu, *Rigid Hilbert bundles and modules* ([arXiv:2612.11067](https://arxiv.org/abs/2612.11067))
- **Python verifier:** [verify_rigid_hilbert_bundles_modules.py](verify_rigid_hilbert_bundles_modules.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [RigidHilbertBundlesModules.lean](lean/RigidHilbertBundlesModules.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact logical separation on locally compact Hausdorff $X$ (`th:hlb.bdl.dlzbl.conds`): finitely presented projective $\implies$ dagger-dualizable $\iff \Gamma_0(p)$ for a finite Hilbert bundle, with non-reversibility witnessed by $X = \bigsqcup_{n \ge 1} \mathbb{CP}^n$.
2. Exact characterization (`th:ft.dlzbl`): finitely presented projective $\iff$ bounded-rank locally trivial bundle trivializable over a finite numerable open cover (Gauss map to Grassmannians over clopen constant-rank loci).
3. Refutation of Eq. `eq:trnc.self.dual` via rank drop of $(P_0 \otimes P_t)\circ \zeta$ and Chern-degree sign reversal on compact Riemann surfaces, plus convex-midpoint non-coisometry.
