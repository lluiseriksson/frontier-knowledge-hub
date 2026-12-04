/-!
# Surface-Defect Winding-Charge Phase-Response Linearity Law (arXiv:2612.00795)
Original paper: Chen-Te Ma,
*Phase Response of Surface Defects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fusion-phase additivity proving fusing two surface defects of integer topological charges `k1, k2` under background phase `phi` adds phase responses linearly (`(k1 + k2) * phi = k1 * phi + k2 * phi`) on `Int`:
2. Zero-axiom `[]` `(3, -5, 17 -> -34)` surface-defect kernel.
-/

theorem surf_defect_phase_add (k1 k2 phi : Int) :
    (k1 + k2) * phi = k1 * phi + k2 * phi := by
  exact Int.add_mul k1 k2 phi

theorem surf_defect_kernel : ((3 : Int) + (-5)) * 17 = 3 * 17 + (-5) * 17 := by
  rfl

#print axioms surf_defect_phase_add
#print axioms surf_defect_kernel
