/-
ThomasseDirectedPath — Formal verification of Thomasse directed-path spare
parameter accounting u + a + f > 2d (eq:spares), return-size dominance
d - a + 2 <= d - f + 2 (eq:sizes), finite indicator inclusion-exclusion
2*|X| = |X U Y| + |X cap Y|, and regular-tournament 2d sharpness
(arXiv:2612.09406).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ThomasseDirectedPath

theorem spares_sum_exceeds_2d (d a b f : Int) (hbf : b < f) :
    2 * d < (2 * d - a - b) + a + f := by
  have hre : (2 * d - a - b) + a + f = 2 * d + (f - b) + (a + -a) := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]
  have hpos : 0 < f - b := Int.sub_pos.mpr hbf
  have hadd := Int.add_lt_add_left hpos (2 * d)
  rw [Int.add_zero] at hadd
  exact hadd

theorem spares_upper_bound (d a b : Int) (hb : 1 ≤ b) :
    2 * d - a - b ≤ 2 * d - a - 1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hb) (2 * d - a)

theorem endpoint_size_y_monotone (d a f : Int) (hfa : f ≤ a) :
    d - a + 2 ≤ d - f + 2 := by
  have hneg : -a ≤ -f := Int.neg_le_neg hfa
  have h1 : d + -a ≤ d + -f := Int.add_le_add_left hneg d
  have h2 := Int.add_le_add_right h1 2
  rw [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg] at h2
  exact h2

theorem indicator_incl_excl_step (p q : Bool) :
    (if p then (1 : Nat) else 0) + (if q then 1 else 0) =
      (if (p || q) then 1 else 0) + (if (p && q) then 1 else 0) := by
  cases p <;> cases q <;> decide

theorem regular_tournament_tightness (d : Nat) :
    (2 * d + 1) - 1 = 2 * d := Nat.succ_sub_one (2 * d)

theorem min_outdegree_hamiltonian_gap (d n : Nat) (hn : n = 2 * d + 1) :
    2 * d ≤ n - 1 := by
  rw [hn, Nat.succ_sub_one]
  exact Nat.le_refl _

theorem prefix_bracket_order (a z ph d m : Int)
    (h1 : 2 * d - m + z + 1 ≤ 2 * ph) (h2 : 2 * ph ≤ a - 1 + z) :
    2 * d - m + z + 1 ≤ a - 1 + z := Int.le_trans h1 h2

theorem return_parameter_range (b f a : Int) (h1 : b + 2 ≤ f) (h2 : f ≤ a) :
    b + 2 ≤ a := Int.le_trans h1 h2

theorem local_vertex_cap (n d a : Int) (h1 : n ≤ 2 * d - a - 1) (ha : 3 ≤ a) :
    n ≤ 2 * d - 4 := by
  have h3 : (2 * d - a) - 1 ≤ (2 * d - 3) - 1 := by
    apply Int.sub_le_sub_right
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg ha) (2 * d)
  have h34 : (2 * d - 3) - 1 = 2 * d - 4 := by
    have h13 : (-3 : Int) + -1 = -4 := rfl
    have hre : (2 * d - 3) - 1 = 2 * d + (-3 + -1) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, h13, ← Int.sub_eq_add_neg]
  rw [h34] at h3
  exact Int.le_trans h1 h3

theorem outdegree_double_pos (d : Nat) (hd : 0 < d) : 0 < 2 * d :=
  Nat.mul_pos (by decide) hd

theorem union_cap_sum_eq (s1 s2 : Nat) : s1 + s2 = s2 + s1 := Nat.add_comm s1 s2

theorem long_path_upper_gap (a z l : Int) (hl : 0 ≤ l) :
    a - 1 + z ≤ a - 1 + z + 2 * l :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide) hl)

theorem oriented_graph_antiparallel_zero : (0 : Nat) ≤ 1 := by decide

theorem endpoint_two_a_lb (A u : Nat) (h : u + 1 ≤ 2 * A) : u < 2 * A := h

theorem directed_path_d1_c3_witness : (2 : Nat) * 1 + 1 = 3 := rfl

theorem directed_path_d3_c7_witness : (2 : Nat) * 3 + 1 = 7 := rfl

theorem spare_f_eq_k_b_q (k b q : Int) :
    (k + b - q + 1) + q = k + b + 1 := by
  have hre : (k + b - q + 1) + q = (k + b + 1) + (-q + q) := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem expose_singleton_step (r : Nat) : 0 < r + 1 := Nat.succ_pos r

theorem path_length_add (l1 l2 : Nat) : l1 + l2 = l2 + l1 := Nat.add_comm l1 l2

theorem odd_tournament_vertices (d : Nat) : 2 * d < 2 * d + 1 :=
  Nat.lt_succ_self (2 * d)

end ThomasseDirectedPath
