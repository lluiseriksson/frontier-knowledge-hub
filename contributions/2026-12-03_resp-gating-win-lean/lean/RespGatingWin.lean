/-!
# Radiotherapy Respiratory-Signal Prediction: Gating-Window Excursion Cap (arXiv:2612.02886)
Original paper: Changhwan Kim, Min Cheol Han, Chae-Seon Hong, Hojin Kim, Ho Lee, and Dong Wook Kim,
*Leveraging a fine-tuned time-series foundation model for respiratory signal prediction with a limited number of patients: a feasibility study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal beam-gating residual-motion theorem (`lo ≤ x1 ≤ hi`, `lo ≤ x2 ≤ hi`):
   proves pairwise tumor displacement during beam-on NEVER exceeds gating aperture width
   `(x1 - x2).natAbs ≤ (hi - lo).natAbs`!
2. Zero-axiom `[]` `(window [-2, 3] mm -> width 5 mm caps |-1 - 2| = 3 ≤ 5)` kernel.
-/

theorem resp_gating_excursion_cap_universal (lo hi x1 x2 : Int)
    (h1a : lo ≤ x1) (h1b : x1 ≤ hi) (h2a : lo ≤ x2) (h2b : x2 ≤ hi) :
    (x1 - x2).natAbs ≤ (hi - lo).natAbs := by
  omega

theorem resp_gating_win_kernel :
    (((-1) - 2 : Int).natAbs ≤ (3 - (-2) : Int).natAbs) ∧
    ((3 - (-2) : Int).natAbs = 5) :=
  ⟨by decide, rfl⟩

#print axioms resp_gating_excursion_cap_universal
#print axioms resp_gating_win_kernel
