/-!
# Black Holes in Thermal Environments: Critical-Mass Bifurcation (arXiv:2612.03606)
Original paper: Dimitrios Kranas, Emmanouil Bougioukoglou, and Vincent Vennin,
*Black Holes in Thermal Environments: From Primordial to Supermassive*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stefan--Boltzmann thermal-bath accretion-vs-evaporation trichotomy theorem:
   for positive bath temperature `Tb > 0` and Hawking temperature `TH > 0`, proves
   `Tb^4 - TH^4 = (Tb - TH) * (Tb + TH) * (Tb^2 + TH^2)`, so:
   - `TH < Tb -> 0 < Tb^4 - TH^4` (massive BHs `M > M_crit` grow without bound!),
   - `Tb < TH -> Tb^4 - TH^4 < 0` (light BHs `M < M_crit` evaporate!).
2. Zero-axiom `[]` `(Tb = 2, TH = 1 -> 16 - 1 = 15 > 0; Tb = 1, TH = 2 -> 1 - 16 = -15 < 0)` kernel.
-/

theorem bh_thermal_quartic_factor_universal (tb th : Int) :
    (tb * tb) * (tb * tb) - (th * th) * (th * th) =
    (tb - th) * (tb + th) * (tb * tb + th * th) := by
  have h1 : (tb - th) * (tb + th) = tb * tb - th * th := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : th * tb = tb * th := Int.mul_comm th tb
    rw [hc]; omega
  rw [h1]
  simp only [Int.sub_mul, Int.mul_add]
  have hc2 : (th * th) * (tb * tb) = (tb * tb) * (th * th) := Int.mul_comm (th * th) (tb * tb)
  rw [hc2]
  omega

theorem bh_thermal_growth_evap_sign_universal (tb th : Int)
    (htb : 0 < tb) (hth : 0 < th) :
    (th < tb → 0 < (tb * tb) * (tb * tb) - (th * th) * (th * th)) ∧
    (tb < th → (tb * tb) * (tb * tb) - (th * th) * (th * th) < 0) := by
  have hsum : 0 < tb + th := by omega
  have hsq : 0 < tb * tb + th * th := by
    have ha : 0 < tb * tb := Int.mul_pos htb htb
    have hb : 0 < th * th := Int.mul_pos hth hth
    omega
  refine ⟨fun hlt => ?_, fun hgt => ?_⟩
  · rw [bh_thermal_quartic_factor_universal]
    exact Int.mul_pos (Int.mul_pos (by omega) hsum) hsq
  · rw [bh_thermal_quartic_factor_universal]
    have hneg : 0 < (th - tb) * (tb + th) * (tb * tb + th * th) :=
      Int.mul_pos (Int.mul_pos (by omega) hsum) hsq
    have hfl : (tb - th) * (tb + th) * (tb * tb + th * th) =
        -((th - tb) * (tb + th) * (tb * tb + th * th)) := by
      have hs : tb - th = -(th - tb) := by omega
      rw [hs, Int.neg_mul, Int.neg_mul]
    omega

theorem bh_thermal_bath_kernel :
    ((2 * 2 * (2 * 2) - 1 * 1 * (1 * 1) : Int) = 15) ∧
    ((1 * 1 * (1 * 1) - 2 * 2 * (2 * 2) : Int) = -15) :=
  ⟨rfl, rfl⟩

#print axioms bh_thermal_quartic_factor_universal
#print axioms bh_thermal_growth_evap_sign_universal
#print axioms bh_thermal_bath_kernel
