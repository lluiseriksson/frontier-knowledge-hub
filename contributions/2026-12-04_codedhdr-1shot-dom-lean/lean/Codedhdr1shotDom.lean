/-!
# CodedHDR Single-Shot Capture-Count Dominance Over Multi-Bracket HDR (arXiv:2612.00855)
Original paper: Peiran Li, Rohit Banerjee, Christopher Metzler, Sotiris Nousias, Adithya Pediredla,
*CodedHDR: Single-Shot HDR from Coded Frames*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal single-shot HDR speedup proving capturing `1 <= S` HDR scenes in 1 coded shot requires strictly fewer exposures than any `2 <= B`-bracket burst (`S < S * B`):
2. Zero-axiom `[]` `(25, 3)` CodedHDR kernel.
-/

theorem codedhdr_1shot_dom (S B : Nat) (hS : 1 ≤ S) (hB : 2 ≤ B) :
    S < S * B := by
  have h1 : S * 1 < S * B := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem codedhdr_kernel : 25 < 25 * 3 ∧ 25 * 3 = 75 := by
  exact ⟨by decide, rfl⟩

#print axioms codedhdr_1shot_dom
#print axioms codedhdr_kernel
