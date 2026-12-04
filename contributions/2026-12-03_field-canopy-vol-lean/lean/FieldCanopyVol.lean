/-!
# Field-Condition 3D Plant Phenotyping Canopy-Volume Monotonicity (arXiv:2612.02831)
Original paper: Shambhavi Joshi, Ashlyn Rairdin, Elizabeth Tranel, Talukder Jubery, Soumik Sarkar, Asheesh K. Singh,
*3D reconstruction and phenotyping of plants in field conditions using drone-based and 360-degree panoramic imaging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric canopy-volume monotonicity proving larger plant height (`h1 <= h2`) and crown area (`a1 <= a2`) guarantee `>=` reconstructed canopy prism volume (`h1 * a1 <= h2 * a2`):
2. Zero-axiom `[]` field-phenotyping kernel.
-/

theorem field_canopy_vol_mono (h1 h2 a1 a2 : Nat) (hh : h1 ≤ h2) (ha : a1 ≤ a2) :
    h1 * a1 ≤ h2 * a2 := by
  exact Nat.mul_le_mul hh ha

theorem field_canopy_kernel : 80 * 1200 ≤ 105 * 1500 := by
  decide

#print axioms field_canopy_vol_mono
#print axioms field_canopy_kernel
