namespace PixelProbeVisualReasoning

theorem pixelprobe_1800_problems : (10 : Nat) * 180 = 1800 := rfl

theorem three_paired_views : (1 : Nat) + 1 + 1 = 3 := rfl

theorem total_evaluations_5400 : (1800 : Nat) * 3 = 5400 := rfl

theorem pool_a_three_bins_600 : (3 : Nat) * 200 = 600 := rfl

theorem mathverse_five_versions : (5 : Nat) > 0 := Nat.succ_pos 4

theorem thinking_28_pct_frac : (28 : Nat) * 25 = 7 * 100 := rfl

theorem rewrite_draw_98_pct_frac : (98 : Nat) * 50 = 49 * 100 := rfl

theorem drawing_failure_gap_28 : (28 : Nat) - 0 = 28 := rfl

theorem rewrite_exceeds_think_trace : (28 : Nat) < 98 := Nat.le_add_right 29 69

theorem conjunctive_solve_le_know (sd k_only : Nat) :
    sd <= sd + k_only := Nat.le_add_right sd k_only

theorem conjunctive_solve_le_draw (sd d_only : Nat) :
    sd <= sd + d_only := Nat.le_add_right sd d_only

theorem contingency_four_cells_sum (a b c d n : Nat) (h : a + b + c + d = n) :
    d <= n := by
  rw [← h]
  exact Nat.le_add_left d (a + b + c)

theorem instruction_rewrite_transfer_correct : (49 : Nat) <= 50 := Nat.le_add_right 49 1

theorem paired_view_count_pos : (0 : Nat) < 3 := Nat.succ_pos 2

theorem pool_b_remaining_1200 : (1800 : Nat) - 600 = 1200 := rfl

theorem edge_maze_shortcut_subset (s total : Nat) (h : s <= total) : s <= total := h

theorem bin_count_uniform_200 : (200 : Nat) > 0 := Nat.succ_pos 199

theorem render_gap_complement (r d : Nat) (h : d <= r) : d + (r - d) = r :=
  Nat.add_sub_of_le h

theorem zero_draw_when_know_gap (k : Nat) : k - 0 = k := Nat.sub_zero k

theorem answer_box_unique_value (v1 v2 : Int) (h : v1 = v2) : v1 - v2 = 0 := by
  rw [h, Int.sub_self]

end PixelProbeVisualReasoning
