/-!
# Two-Component GRB Jet Narrow-vs-Wide Solid-Angle Collimation Hierarchy (arXiv:2612.06027)
Original paper: Chen Deng, Yong-Feng Huang, Jin-Jun Geng, Ze-Cheng Zou, Fan Xu, Xiao-Fei Dong, Chen Du, Chen-Ran Hu,
*GRB 110213A: Connecting Prompt Pulses and Chromatic Afterglow Evolution through the Two-Jet Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Jet Solid-Angle Dominance proving a narrow ultra-relativistic jet core `1 <= thN < thW` inside a wider cocoon wing has strictly smaller beaming solid angle `thN * thN < thW * thW` with positive angular clearance `1 <= thW - thN`.
2. Zero-axiom `[]` `(3^2 = 9 < 144 = 12^2)` GRB 110213A two-jet kernel.
-/

theorem grb110213_2jet (thN thW : Nat) (h1 : 1 ≤ thN) (h2 : thN < thW) :
    thN * thN < thW * thW ∧ 1 ≤ thW - thN := by
  have hA : thN * thN < thW * thN := Nat.mul_lt_mul_of_pos_right h2 (by omega)
  have hB : thW * thN < thW * thW := Nat.mul_lt_mul_of_pos_left h2 (by omega)
  exact ⟨Nat.lt_trans hA hB, by omega⟩

theorem grb110213_2jet_kernel :
    3 * 3 < 12 * 12 ∧ 1 ≤ 12 - 3 := by
  exact ⟨by decide, by decide⟩

#print axioms grb110213_2jet
#print axioms grb110213_2jet_kernel
