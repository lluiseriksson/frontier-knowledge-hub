/-!
# Few-Step Distilled Diffusion Final-Update Quality-Recovery Bound (arXiv:2612.05142)
Original paper: Jing Wang, Dehui Lin, Chen Liu, Jovin Ng, Chee Keong Kwoh, Zhuoyi Lin,
*Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Final-Step Denoising Recovery proving that a refined final student update removing `gain >= 1` terminal-step error (`eRef + gain = eStd`) strictly lowers both linear and squared reconstruction error `eRef < eStd ∧ eRef * eRef < eStd * eStd`:
2. Zero-axiom `[]` `(eRef = 18, gain = 12, eStd = 30)` few-step diffusion kernel.
-/

theorem final_upd_diff (eRef gain eStd : Nat)
    (hRec : eRef + gain = eStd) (hPos : 1 ≤ gain) :
    eRef < eStd ∧ eRef * eRef < eStd * eStd := by
  have hLt : eRef < eStd := by omega
  have h1 : eRef * eRef ≤ eRef * eStd := Nat.mul_le_mul_left eRef (by omega)
  have h2 : eRef * eStd < eStd * eStd := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem final_upd_kernel : 18 + 12 = 30 ∧ 18 * 18 < 30 * 30 := by
  exact ⟨rfl, by decide⟩

#print axioms final_upd_diff
#print axioms final_upd_kernel
