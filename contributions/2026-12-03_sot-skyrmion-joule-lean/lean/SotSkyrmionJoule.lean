/-!
# SOT Skyrmion Dynamics: Joule Heating Even-Current Symmetry & Substrate Cooling (arXiv:2612.03933)
Original paper: W. Bouckaert, J. J. Chilinquinga-Jacome, Y. Sassi, S. Collin, F. Godel, et al.,
*Role of substrate thermal dissipation in spin-orbit torque-driven skyrmion dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joule-heating substrate-dissipation theorem (`ΔT(Rth, Re, I) = Rth * Re * I²`):
   for electrical resistance `Re > 0`, nonzero SOT current `I ≠ 0`, and improved substrate thermal
   resistance `0 < Rth2 < Rth1`, proves:
   - Exact current-reversal invariance `ΔT(Rth1, Re, -I) = ΔT(Rth1, Re, I) > 0`,
   - Strict thermal suppression `ΔT(Rth2, Re, I) < ΔT(Rth1, Re, I)`!
2. Zero-axiom `[]` `(Re = 50, I = 2 -> Rth = 2 gives ΔT = 400 < 2000 at Rth = 10)` kernel.
-/

def jouleDT (Rth Re I : Int) : Int := Rth * Re * (I * I)

theorem sot_skyrmion_joule_dissipation_universal (Rth1 Rth2 Re I : Int)
    (hR2 : 0 < Rth2) (hR : Rth2 < Rth1) (hRe : 0 < Re) (hI : I ≠ 0) :
    jouleDT Rth1 Re (-I) = jouleDT Rth1 Re I ∧
    0 < jouleDT Rth2 Re I ∧
    jouleDT Rth2 Re I < jouleDT Rth1 Re I := by
  have hI2 : 0 < I * I := by
    match Int.decLt 0 I with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse hnp =>
        have hn : 0 < -I := by omega
        have h1 : 0 < (-I) * (-I) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  have hsym : jouleDT Rth1 Re (-I) = jouleDT Rth1 Re I := by simp only [jouleDT, Int.neg_mul_neg]
  have hpos : 0 < jouleDT Rth2 Re I := Int.mul_pos (Int.mul_pos hR2 hRe) hI2
  have hdiff : 0 < (Rth1 - Rth2) * Re * (I * I) := Int.mul_pos (Int.mul_pos (by omega) hRe) hI2
  simp only [Int.sub_mul] at hdiff
  simp only [jouleDT]
  exact ⟨hsym, hpos, by omega⟩

theorem sot_skyrmion_joule_kernel :
    jouleDT 2 50 2 = 400 ∧ jouleDT 10 50 (-2) = 2000 ∧ (400 < 2000) :=
  ⟨rfl, rfl, by decide⟩

#print axioms sot_skyrmion_joule_dissipation_universal
#print axioms sot_skyrmion_joule_kernel
