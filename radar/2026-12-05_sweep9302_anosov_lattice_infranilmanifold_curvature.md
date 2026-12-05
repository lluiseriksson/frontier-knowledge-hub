# Sweep #9302 — Higher-Rank Lattice Anosov Rigidity, Parallel-Transport Weight Filtering & Nilradical Curvature Annihilation (`arXiv:2611.36597`, Cycle #649)

- **Date:** 2026-12-05
- **Paper:** *On the classification of volume-preserving Anosov actions by higher-rank lattices*, `arXiv:2611.36597` (`Dynamical Systems & Differential Geometry / Higher-Rank Rigidity`)
- **Contribution:** [#8968 — `contributions/2026-12-05_anosov_lattice_infranilmanifold_curvature/NOTE.md`](../contributions/2026-12-05_anosov_lattice_infranilmanifold_curvature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9332` | **Lemma ID:** `LEM-2026-12-05-333316008`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_anosov_lattice_infranilmanifold_curvature.py`, `-W error`, 358 exact checks, sha256 `87c7867224e78e0353c8842520f085015e80f1786fefd757a78ede411b2614dd`) + Lean 4.36.0 (`AnosovLatticeInfranilmanifoldCurvature.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `87c7867224e78e0353c8842520f085015e80f1786fefd757a78ede411b2614dd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Unconstrained-dimension Zimmer Anosov rigidity (`thm:main`): any volume-preserving `C^{2+eta}` action of a lattice `Gamma < G` (`rank_R(G) >= 2`) containing an Anosov element on a closed manifold `M` is `C^{2+eta'}`-conjugate (and `C^infty` when smooth) to an affine action on an infranilmanifold `Pi \ N`.
Parallel-transport restricted-weight filtering (`sec5`): along a curve of length `ell < 1` tangent to a primitive weight `xi`, Cartan `Z^r`-invariance forces `V_lambda -> V_nu` blocks to vanish unless `nu - lambda = t * xi` with `t >= 1`, yielding `O(ell^t) <= O(ell)` local Lipschitzness and `C^{1+beta}` via Butler rigidity.
Bianchi Jacobi & nilradical curvature annihilation (`sec6conclusion`): stabilizing `C`-orbits builds a Holder metric connection with constant parallel torsion `T_0` and curvature `R_0`; invertible Cartan action on `V` forces `[V, V] subset V` inside the nilradical of `c_* + V`, proving `R_0 = 0`.
Developing-map regularity bootstrap (`sec7`): integrating global parallel frames on `tilde M` identifies `tilde M ~ N` as a nilpotent Lie group with Lie bracket `-T_0`, bootstrapping `dH_x = l_{H(x)} e_x^{-1}` from `C^1` to `C^{2+beta}` while Bieberbach ensures finite linear holonomy.
