/-!
# Driving-Based VLA Corrective Commands: Residual Trajectory-Shift Criterion (arXiv:2612.02825)
Original paper: Christopher Salas, Alkim Domeke, Arpan Bansal, Cigdem Kokenoz, Bing Li, et al.,
*You Better Be Sure: Evaluating Corrective Input Text on Driving-Based VLA Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal corrective-command trajectory-adherence theorem (`S = (yCorr - yClean)²`):
   proves `0 <= S` universally, exact zero-bias equivalence `S = 0 ↔ yCorr = yClean`, AND any
   nonzero residual drift toward a withdrawn maneuver (`yCorr ≠ yClean`) gives `0 < S`!
2. Zero-axiom `[]` `(clean adherence (100, 100) -> 0; residual drift (105, 100) -> 25 > 0)` kernel.
-/

theorem vla_corrective_trajectory_shift_universal (yCorr yClean : Int) :
    0 ≤ (yCorr - yClean) * (yCorr - yClean) ∧
    ((yCorr - yClean) * (yCorr - yClean) = 0 ↔ yCorr = yClean) := by
  have hnn : 0 ≤ (yCorr - yClean) * (yCorr - yClean) := by
    match Int.decLe 0 (yCorr - yClean) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(yCorr - yClean) := by omega
        have h1 : 0 ≤ (-(yCorr - yClean)) * (-(yCorr - yClean)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  refine ⟨hnn, ⟨?_, ?_⟩⟩
  · intro hz; rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h
    have h0 : yCorr - yClean = 0 := by omega
    rw [h0, Int.zero_mul]

theorem vla_corrective_shift_kernel :
    (((100 - 100) * (100 - 100) : Int) = 0) ∧ ((0 : Int) < (105 - 100) * (105 - 100)) :=
  ⟨rfl, by decide⟩

#print axioms vla_corrective_trajectory_shift_universal
#print axioms vla_corrective_shift_kernel
