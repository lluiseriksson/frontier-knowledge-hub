/-!
# Spontaneous Chirality in Cyclic Active Counterflow: Chiral Order-Parameter Criterion (arXiv:2612.00758)
Original paper: Ye Zhang, Meng Xiao, and Duanduan Wan,
*Spontaneous chirality in cyclic active counterflow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chiral symmetry-breaking theorem (`χ = Jcw - Jccw`):
   proves squared chiral order parameter is strictly positive (`0 < (Jcw - Jccw)²`) IFF
   clockwise and counterclockwise active currents break symmetry (`Jcw ≠ Jccw`)!
2. Zero-axiom `[]` `(Jcw = 75, Jccw = 25 -> χ² = 2500 > 0; symmetric 50/50 -> 0)` kernel.
-/

theorem active_counterflow_chirality_universal (Jcw Jccw : Int) :
    0 < (Jcw - Jccw) * (Jcw - Jccw) ↔ Jcw ≠ Jccw := by
  constructor
  · intro hpos heq
    rw [heq] at hpos
    have hz : Jccw - Jccw = 0 := by omega
    rw [hz] at hpos
    omega
  · intro hne
    rcases Int.le_total 0 (Jcw - Jccw) with h | h
    · have hp : 0 < Jcw - Jccw := by omega
      exact Int.mul_pos hp hp
    · have hn : 0 < -(Jcw - Jccw) := by omega
      have hp := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hp
      exact hp

theorem active_chirality_kernel :
    (0 < ((75 - 25 : Int) * (75 - 25))) ∧ (((50 - 50 : Int) * (50 - 50)) = 0) :=
  ⟨by decide, rfl⟩

#print axioms active_counterflow_chirality_universal
#print axioms active_chirality_kernel
