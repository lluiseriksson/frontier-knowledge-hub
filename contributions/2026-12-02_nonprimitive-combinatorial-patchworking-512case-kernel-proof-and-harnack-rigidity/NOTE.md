# Non-Primitive Combinatorial Patchworking of Maximal Real Algebraic Plane Curves: Exhaustive 512-Case Kernel Proof of `lem_linear_algebra`, Pick Cone-Height Characterization & Combinatorial Harnack Rigidity (arXiv:2612.02308)

- **Target paper:** Aloïs Demory, *"Non-primitive combinatorial patchworking of maximal real algebraic plane curves"* ([arXiv:2612.02308](https://arxiv.org/abs/2612.02308)).
- **Original author attribution & separation of contributions:**
  - **Original results by Aloïs Demory (2026):** Extension of Itenberg's combinatorial Harnack proof to non-primitive triangulations of $\Delta_d$ (even $d$), Lemma `lem_linear_algebra`, Lemma `lem_cone_height_1`, Corollary `cor_harnack`, and Theorem `main_thm` (every maximal even-degree non-primitive patchworked curve is isotopic to a primitive patchworked curve).
  - **Our independent machine-checked verification & formalization:**
    1. **Complete Exhaustive 512-Case Kernel Certification of `lem_linear_algebra` (`lem_linear_algebra_all_512_cert`, ZERO-AXIOM):** Verifies directly inside the Lean 4.36.0 kernel (zero axioms!) that the exact quadrant solution count of $\sigma^*(O(v_1)) = \sigma^*(O(v_2)) \neq \sigma^*(O(v_3))$ matches all four branches (`1, 0, 4, 2`) across all $4^3 \times 2^3 = 512$ parity-sign configurations.
    2. **Constructive Pick Cone-Height Characterization (`lem_cone_height_1_pick_iff`):** Universal proof over `Nat` that $2I = (k-1)L = 0 \iff k = 1$ for all $k, L \ge 1$ (and for $L=1$, $k$ must be odd).
    3. **Exact $\Delta_d$ Interior Lattice Count & Harnack Equality Rigidity (`delta_d_interior_lattice_count`, `combinatorial_harnack_telescoping_and_rigidity`):** Universal Lean 4 proofs of $2 \cdot \#(\mathring{\Delta}_d \cap \mathbb{Z}^2) = (d-1)(d-2)$ and that attaining Harnack maximality forces exact equality at initialization, at every progression step, and at $V_{\mathrm{used}}^{i_0} = \mathring{\Delta}_d \cap \mathbb{Z}^2$.
    4. **Concrete Non-Primitive Maximal Degree-4 Viro Curve & Primitive Refinement:** Exact integer verification of an explicit degree-4 non-primitive triangulation containing an area-1 height-1 cone triangle, certifying 4 closed ovals on $\mathbb{RP}^2$ both before and after primitive refinement.

## Verification Ledger
- **Python (`verify_nonprimitive_patchworking_harnack.py`):** pure stdlib, zero float (`AST_AUDIT: 0/0/0`), `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`NonPrimitivePatchworkingHarnack.lean`):** `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4/4` theorems (`1` ZERO-AXIOM).
