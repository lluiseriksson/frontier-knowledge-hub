# Research Pack: arXiv:2612.10938 (`MechanicalDualityHiddenSymmetry`)

- **Paper:** `arXiv:2612.10938` (`cond-mat.soft`)
- **Title:** 3D Mechanical Structures with Duality-Induced Hidden Symmetry
- **Authors:** Ji-Dong Hu, Yu-Qiang Ma, Qun-Li Lei
- **Sweep / Cycle:** `SW=19959` / `Cycle #1952` / `OPP-2026-12-08-19989`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural stiffness, compatibility-equilibrium duality, and Maxwell-Calladine zero-mode counting identities underlying 3D mechanical structures with duality-induced hidden symmetries (`eq:hinge_H`): positive semidefiniteness of the harmonic spring/hinge elastic Hamiltonian $H = \frac{1}{2} \sum_{i<j} \lambda_{ij} [(\mathbf u_i - \mathbf u_j)\cdot \mathbf e_{ij}]^2 = \frac{1}{2} \mathbf X^\top \mathcal{D} \mathbf X \ge 0$, rigid-translation zero-mode annihilation ($\mathbf u_i = \mathbf u_0 \implies H = 0$), exact Maxwell-Calladine topological index $N_0 - N_{\mathrm{ss}} = d N - N_{\mathrm{bond}}$, and self-dual dynamical matrix congruence $\mathcal{D}' = U^\top \mathcal{D} U$ preserving quadratic energy forms in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_mechanical_duality_hidden_symmetry.py` — Pure-stdlib zero-float exact rational lattice-mechanics verifier.
- `lean/MechanicalDualityHiddenSymmetry.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
