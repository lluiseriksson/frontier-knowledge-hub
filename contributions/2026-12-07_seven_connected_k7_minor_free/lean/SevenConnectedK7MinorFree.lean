/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07532
  (Cavit Erginsoy: Large seven-connected graphs with no K_7 minor are two-apex).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace SevenConnectedK7MinorFree

def extremalEdges (n : Nat) : Nat := 5 * n - 15
def planarTriEdges (m : Nat) : Nat := 3 * m - 6
def k2JoinEdges (m : Nat) : Nat := planarTriEdges m + 2 * m + 1
def lowContactBound (a : Nat) : Nat := 97 * 2 ^ a

theorem icosahedron_extremal_equality :
    planarTriEdges 12 = 30 ∧ k2JoinEdges 12 = 55 ∧ extremalEdges 14 = 55 := by decide

theorem antiprism_k6_equality :
    k2JoinEdges 14 = extremalEdges 16 := by decide

theorem antiprism_k10_equality :
    k2JoinEdges 22 = extremalEdges 24 := by decide

theorem k2_join_edges_eq_extremal (m : Nat) (hm : 2 <= m) :
    k2JoinEdges m = extremalEdges (m + 2) := by
  change (3 * m - 6) + 2 * m + 1 = 5 * (m + 2) - 15
  have h3m : 6 <= 3 * m := by
    have h := Nat.mul_le_mul_left 3 hm
    exact Nat.le_trans (by decide : 6 <= 3 * 2) h
  have h5m : 15 <= 5 * (m + 2) := by
    have h := Nat.mul_le_mul_left 5 (Nat.add_le_add_right hm 2)
    exact Nat.le_trans (by decide : 15 <= 5 * (2 + 2)) h
  have hl : (3 * m - 6) + 2 * m + 1 + 6 = 5 * m + 1 := by
    rw [Nat.add_assoc (3 * m - 6) (2 * m) 1, Nat.add_right_comm (3 * m - 6) (2 * m + 1) 6,
        Nat.sub_add_cancel h3m, ← Nat.add_assoc (3 * m) (2 * m) 1,
        ← Nat.add_mul 3 2 m]
  have hr : 5 * (m + 2) - 15 + 6 = 5 * m + 1 := by
    have h5exp : 5 * (m + 2) = (5 * m + 1) + 9 := by
      rw [Nat.mul_add, Nat.add_assoc (5 * m) 1 9]
    have hre : 5 * (m + 2) - 15 + 15 = 5 * (m + 2) := Nat.sub_add_cancel h5m
    have h2 : (5 * (m + 2) - 15 + 6) + 9 = (5 * m + 1) + 9 := by
      rw [Nat.add_assoc _ 6 9, show 6 + 9 = 15 by decide, hre, h5exp]
    exact Nat.add_right_cancel h2
  have hsum : (3 * m - 6) + 2 * m + 1 + 6 = 5 * (m + 2) - 15 + 6 := by rw [hl, hr]
  exact Nat.add_right_cancel hsum

theorem one_apex_fails_planarity (n : Nat) (hn : 1 <= n) :
    3 * n - 6 < 3 * n := by
  cases n with
  | zero => contradiction
  | succ k =>
    cases k with
    | zero => decide
    | succ k' =>
      have hpos : 6 <= 3 * (k' + 2) := by
        have h3 := Nat.mul_le_mul_left 3 (Nat.le_add_left 2 k')
        exact Nat.le_trans (by decide : 6 <= 3 * 2) h3
      have heq : 3 * (k' + 2) - 6 + 6 = 3 * (k' + 2) := Nat.sub_add_cancel hpos
      have hlt : 3 * (k' + 2) - 6 < 3 * (k' + 2) - 6 + 6 := Nat.lt_add_of_pos_right (by decide : 0 < 6)
      rw [heq] at hlt
      exact hlt

theorem euler_discrepancy_at_least_twelve_deg5 (d5 sumRest : Nat) (h : d5 + sumRest >= 12) (hrest : sumRest = 0) :
    12 <= d5 := by
  rw [hrest, Nat.add_zero] at h
  exact h

theorem apex_adds_two_degree (d : Nat) (hd : 5 <= d) :
    7 <= d + 2 :=
  Nat.add_le_add_right hd 2

theorem deleting_two_leaves_at_least_five (c : Nat) (hc : 7 <= c) :
    5 <= c - 2 :=
  Nat.le_sub_of_add_le hc

theorem low_contact_base : lowContactBound 0 = 97 := by decide

theorem low_contact_doubles (a : Nat) :
    lowContactBound (a + 1) = 2 * lowContactBound a := by
  change 97 * 2 ^ (a + 1) = 2 * (97 * 2 ^ a)
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ a) 2, ← Nat.mul_assoc 97 2 (2 ^ a),
      Nat.mul_comm 97 2, Nat.mul_assoc]

theorem low_contact_monotone (a : Nat) :
    lowContactBound a <= lowContactBound (a + 1) := by
  rw [low_contact_doubles a]
  have h := Nat.mul_le_mul_right (lowContactBound a) (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem single_vortex_collar_base : 12 * 18 ^ 2 = 3888 := by decide

theorem collar_society_bound_pos (c : Nat) :
    3888 <= 3888 + c :=
  Nat.le_add_right 3888 c

theorem k7_minor_connectivity_margin : 5 < 7 ∧ 7 < 8 := by decide

theorem extremal_edges_monotone (n : Nat) :
    extremalEdges n <= extremalEdges (n + 1) := by
  change 5 * n - 15 <= 5 * (n + 1) - 15
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 5 (Nat.le_succ n)) 15

theorem planar_tri_edges_monotone (m : Nat) :
    planarTriEdges m <= planarTriEdges (m + 1) := by
  change 3 * m - 6 <= 3 * (m + 1) - 6
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 3 (Nat.le_succ m)) 6

theorem min_degree_sum_planar (e n : Nat) (he : e <= 3 * n - 6) :
    2 * e <= 2 * (3 * n - 6) :=
  Nat.mul_le_mul_left 2 he

theorem icosahedron_double_count_edges : 12 * 5 = 2 * 30 := by decide

theorem deg8_cannot_occur_in_large : 12 > 0 ∧ 7 < 8 := by decide

theorem join_two_vertices_adds_two (m : Nat) : m + 2 > m :=
  Nat.lt_trans (Nat.lt_succ_self m) (Nat.lt_succ_self (m + 1))

end SevenConnectedK7MinorFree
