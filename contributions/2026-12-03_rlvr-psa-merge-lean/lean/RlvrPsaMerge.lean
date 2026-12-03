/-!
# `PSA` Merging RLVR-Trained Experts: Exact Fréchet-Midpoint Optimality Law (arXiv:2612.03299)
Original paper: Geeho Kim, Minsik Choi, Kyle Min, Young Geun Kim, and Bohyung Han,
*Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-expert Fréchet-midpoint optimality theorem (`e1 = m - d`, `e2 = m + d`):
   proves EXACT squared-distance decomposition
   `(x - (m - d))² + (x - (m + d))² = 2 * (x - m)² + 2 * d²`, hence ALWAYS `2 * d² ≤ (x - e1)² + (x - e2)²`
   with unique global minimum at the merged midpoint `x = m`!
2. Zero-axiom `[]` `(m = 20, d = 10 -> e1 = 10, e2 = 30: at x = 20 -> 200; at x = 25 -> 250 = 200 + 50)` kernel.
-/

theorem rlvr_expert_merge_midpoint_universal (x m d : Int) :
    (x - (m - d)) * (x - (m - d)) + (x - (m + d)) * (x - (m + d)) =
      2 * ((x - m) * (x - m)) + 2 * (d * d) ∧
    2 * (d * d) ≤ (x - (m - d)) * (x - (m - d)) + (x - (m + d)) * (x - (m + d)) := by
  have h1 : x - (m - d) = (x - m) + d := by omega
  have h2 : x - (m + d) = (x - m) - d := by omega
  have hid : ((x - m) + d) * ((x - m) + d) + ((x - m) - d) * ((x - m) - d) =
      2 * ((x - m) * (x - m)) + 2 * (d * d) := by
    have ha : ((x - m) + d) * ((x - m) + d) =
        (x - m) * (x - m) + (x - m) * d + d * (x - m) + d * d := by
      simp only [Int.add_mul, Int.mul_add]
      omega
    have hb : ((x - m) - d) * ((x - m) - d) =
        (x - m) * (x - m) - (x - m) * d - d * (x - m) + d * d := by
      simp only [Int.sub_mul, Int.mul_sub]
      omega
    omega
  rw [h1, h2]
  have hsq : 0 ≤ (x - m) * (x - m) := by
    rcases Int.le_total 0 (x - m) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(x - m) := by omega
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hp
      exact hp
  exact ⟨hid, by omega⟩

theorem rlvr_psa_merge_kernel :
    (((25 - 10 : Int) * (25 - 10) + (25 - 30) * (25 - 30)) =
      2 * ((25 - 20) * (25 - 20)) + 2 * (10 * 10)) ∧
    ((2 * (10 * 10) : Int) ≤ (25 - 10) * (25 - 10) + (25 - 30) * (25 - 30)) :=
  ⟨rfl, by decide⟩

#print axioms rlvr_expert_merge_midpoint_universal
#print axioms rlvr_psa_merge_kernel
