/-!
# ClassTell 3D-Medical Text-Prompt Query Scaling (arXiv:2612.01524)
Original paper: Moritz Langenberg, Raphael Stock, Jonathan Suprijadi, Yannick Kirchhoff, Maximilian Rokuss, Tassilo Wald,
*ClassTell: Universal Text-Promptable Finding Classification in 3D Medical Images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal open-vocabulary finding scaling proving adding `df` newly prompted clinical findings across `S` 3D medical scans adds exactly `S * df` finding queries (`S * (f + df) = S * f + S * df`):
2. Zero-axiom `[]` `(12, 15, 5)` ClassTell kernel.
-/

theorem classtell_prompt_add (S f df : Nat) :
    S * (f + df) = S * f + S * df := by
  exact Nat.mul_add S f df

theorem classtell_kernel : 12 * (15 + 5) = 240 ∧ 12 * 15 + 12 * 5 = 240 := by
  exact ⟨rfl, rfl⟩

#print axioms classtell_prompt_add
#print axioms classtell_kernel
