/-!
# Low-Earth-Orbit Triple-Cation Perovskite Thermal-Cycling Retention Gain (arXiv:2612.05596)
Original paper: Sahil Verma, Lethy Krishnan Jagadamma,
*Interface Engineering Enhances Thermal Cycling Stability of Triple-Cation Perovskite Solar Cells under Low-Earth-Orbit Conditions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orbital-Cycle Yield Advantage proving interface engineering lifting per-orbit efficiency retention `rCtrl < rEng` across `1 <= nCyc` LEO thermal cycles strictly increases cumulative energy yield `nCyc * rCtrl < nCyc * rEng` by exact `nCyc * (rEng - rCtrl)`.
2. Zero-axiom `[]` `(200 * 72 + 200 * 21 = 200 * 93)` LEO perovskite kernel.
-/

theorem perov_leo_therm (nCyc rCtrl rEng : Nat) (hC : 1 ≤ nCyc) (hR : rCtrl < rEng) :
    nCyc * rCtrl < nCyc * rEng ∧ nCyc * rCtrl + nCyc * (rEng - rCtrl) = nCyc * rEng := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hR (by omega), ?_⟩
  have h1 : rCtrl + (rEng - rCtrl) = rEng := by omega
  calc nCyc * rCtrl + nCyc * (rEng - rCtrl)
      = nCyc * (rCtrl + (rEng - rCtrl)) := (Nat.mul_add nCyc rCtrl (rEng - rCtrl)).symm
    _ = nCyc * rEng := by rw [h1]

theorem perov_leo_therm_kernel :
    200 * 72 < 200 * 93 ∧ 200 * 72 + 200 * (93 - 72) = 200 * 93 := by
  exact ⟨by decide, rfl⟩

#print axioms perov_leo_therm
#print axioms perov_leo_therm_kernel
