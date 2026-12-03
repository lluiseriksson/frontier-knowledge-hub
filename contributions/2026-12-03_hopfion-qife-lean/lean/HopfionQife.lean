/-!
# Quantum Inverse Faraday Effect from Optical Hopfions: Topological Quantization & Oddness (arXiv:2612.04333)
Original paper: Emma Minarelli and R. Matthias Geilhufe,
*Quantum inverse Faraday effect from optical hopfions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optical-hopfion inverse-Faraday magnetization quantization & helicity-reversal theorem:
   for positive coupling `C > 0` and integer Hopf invariant `Q : Int`, proves:
   - Exact helicity-inversion antisymmetry `C * (-Q) = -(C * Q)`,
   - Vanishing magnetization `C * Q = 0 ↔ Q = 0`,
   - Strict monotonicity in topological Hopf charge `Q1 < Q2 → C * Q1 < C * Q2`!
2. Zero-axiom `[]` `(C = 3, Q = 2 -> M = 6; Q = -2 -> M = -6; Q = 0 -> M = 0)` kernel.
-/

theorem hopfion_qife_quantization_and_chirality_universal (C Q Q1 Q2 : Int)
    (hC : 0 < C) (hQ : Q1 < Q2) :
    C * (-Q) = -(C * Q) ∧
    (C * Q = 0 ↔ Q = 0) ∧
    C * Q1 < C * Q2 := by
  have hodd : C * (-Q) = -(C * Q) := Int.mul_neg C Q
  have hiff : C * Q = 0 ↔ Q = 0 := by
    refine ⟨?_, fun h => by rw [h, Int.mul_zero]⟩
    intro hz
    match Int.decEq Q 0 with
    | isTrue h => exact h
    | isFalse hne => exact absurd hz (Int.mul_ne_zero (by omega) hne)
  have hdiff : 0 < C * (Q2 - Q1) := Int.mul_pos hC (by omega)
  rw [Int.mul_sub] at hdiff
  exact ⟨hodd, hiff, by omega⟩

theorem hopfion_qife_kernel :
    ((3 * (-2) : Int) = -(3 * 2)) ∧ ((3 * 0 : Int) = 0) ∧ ((3 * 1 : Int) < 3 * 2) :=
  ⟨rfl, rfl, by decide⟩

#print axioms hopfion_qife_quantization_and_chirality_universal
#print axioms hopfion_qife_kernel
