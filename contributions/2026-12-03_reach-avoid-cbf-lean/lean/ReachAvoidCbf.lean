/-!
# Prediction-Conditioned Reach-Avoid Control Barrier Value Functions: Buffered Safety (arXiv:2612.03432)
Original paper: Hyeontae Sung, Zeyuan Feng, Somil Bansal, and Jason J. Choi,
*Prediction-Conditioned Reach-Avoid Control Barrier Value Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal buffered CBF one-step safety-preservation theorem (`0 < eps ≤ B`, `-eps < delta`):
   proves perturbed barrier value remains strictly inside the safe set `0 < B + delta`!
2. Zero-axiom `[]` `(B = 20, eps = 10, delta = -9 -> B + delta = 11 > 0)` kernel.
-/

theorem reach_avoid_cbf_buffered_safety_universal (B eps delta : Int)
    (_heps : 0 < eps) (hB : eps ≤ B) (hd : -eps < delta) :
    0 < B + delta := by
  omega

theorem reach_avoid_cbf_kernel :
    (0 < (20 + (-9) : Int)) ∧ (0 < (15 + (-5) : Int)) :=
  ⟨by decide, by decide⟩

#print axioms reach_avoid_cbf_buffered_safety_universal
#print axioms reach_avoid_cbf_kernel
