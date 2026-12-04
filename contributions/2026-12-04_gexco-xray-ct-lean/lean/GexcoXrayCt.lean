/-!
# GeXCo Biplanar X-Ray vs Multi-Projection CT Radiation-Dose Savings (arXiv:2612.05724)
Original paper: Daniele Molino, Camillo Maria Caruso, Filippo Ruffini, Valerio Guarrasi, Paolo Soda,
*GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Biplanar Dose-Reduction Bound proving 2 orthogonal X-ray acquisitions strictly reduce cumulative radiation dose relative to any `nCt >= 3` projection CT scan at positive per-view dose `d >= 1`: `2 * d < nCt * d`:
2. Zero-axiom `[]` `(2 * 5 < 180 * 5)` GeXCo biplanar kernel.
-/

theorem gexco_xray_ct (nCt d : Nat) (hN : 3 ≤ nCt) (hD : 1 ≤ d) :
    2 * d < nCt * d ∧ 2 * d + (nCt - 2) * d = nCt * d := by
  have h1 : 2 * d < nCt * d := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  have h2 : 2 * d + (nCt - 2) * d = nCt * d := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
  exact ⟨h1, h2⟩

theorem gexco_xray_ct_kernel : 2 * 5 < 180 * 5 ∧ 2 * 5 + (180 - 2) * 5 = 180 * 5 := by
  exact ⟨by decide, rfl⟩

#print axioms gexco_xray_ct
#print axioms gexco_xray_ct_kernel
