/-
  arXiv:2612.10723 — Sullivan's Multi-Bubble Isoperimetric Conjecture & Spherical Analogue
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SphericalMultibubbleCluster

def perBubble3 (s12 s13 s23 : Int) : Int :=
  (s12 + s13) + (s12 + s23) + (s13 + s23)

theorem perimeter_double_two (s12 s21 : Int) (hs : s12 = s21) :
    s12 + s21 = 2 * s12 := by
  rw [← hs]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem perimeter_double_three (s12 s13 s23 : Int) :
    perBubble3 s12 s13 s23 = 2 * (s12 + s13 + s23) := by
  unfold perBubble3
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  rw [Int.add_comm s12 s23]
  rw [← Int.add_assoc (s12 + s13) s23 s12]
  rw [Int.add_assoc (s12 + s13 + s23) s12 (s13 + s23)]
  rw [← Int.add_assoc s12 s13 s23]

theorem sym_interface_comm (a b : Int) (h : a = b) : b = a := h.symm

theorem interface_self_zero (z : Int) (h : z = 0) : z + z = 0 := by rw [h]; rfl

theorem vol_part_two (v1 v2 sig : Int) (h : v1 + v2 = sig) :
    sig - v1 = v2 := by
  rw [← h, Int.add_comm v1 v2, Int.add_sub_cancel]

theorem vol_part_three (v1 v2 v3 sig : Int) (h : v1 + v2 + v3 = sig) :
    sig - (v1 + v2) = v3 := by
  rw [← h, Int.add_comm (v1 + v2) v3, Int.add_sub_cancel]

theorem vol_part_remaining_pos {v rem sig : Int} (hv : 0 < v) (hsum : v + rem = sig) :
    rem < sig := by
  rw [← hsum]
  have h1 := Int.add_lt_add_right hv rem
  rw [Int.zero_add] at h1
  exact h1

theorem bubble_count_min {q n : Int} (hq : 2 <= q) (hn : q <= n + 2) :
    0 <= n := by
  have h1 : 2 <= n + 2 := Int.le_trans hq hn
  have h2 := Int.add_le_add_right h1 (-2)
  rw [Int.add_assoc n 2 (-2), Int.add_right_neg, Int.add_zero] at h2
  exact h2

theorem bubble_count_ambient_lift {q n : Int} (hn : q <= n + 2) :
    q <= (n + 1) + 2 :=
  Int.le_trans hn (by
    rw [Int.add_assoc n 1 2, Int.add_comm 1 2, ← Int.add_assoc n 2 1]
    exact Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1))

theorem force_balance_zero (f beta : Int) (h : f = -beta) :
    f + beta = 0 := by
  rw [h, Int.add_left_neg]

theorem force_balance_scale (c f beta : Int) (h : f + beta = 0) :
    c * f + c * beta = 0 := by
  rw [← Int.mul_add, h, Int.mul_zero]

theorem triple_junction_balance (v12 v23 v31 : Int) (h : v12 + v23 + v31 = 0) :
    v12 + v23 = -v31 := by
  have heq : (v12 + v23 + v31) + -v31 = 0 + -v31 := congrArg (fun z => z + -v31) h
  rw [Int.add_assoc (v12 + v23) v31 (-v31), Int.add_right_neg, Int.add_zero, Int.zero_add] at heq
  exact heq

theorem triple_junction_perm (v12 v23 v31 : Int) (h : v12 + v23 + v31 = 0) :
    v23 + v31 + v12 = 0 := by
  rw [Int.add_assoc v23 v31 v12, Int.add_comm v23 (v31 + v12), Int.add_assoc v31 v12 v23]
  rw [Int.add_comm v31 (v12 + v23)]
  exact h

theorem per_half_sum_exact (p u : Int) (h : p = 2 * u) : 2 * u = p := h.symm

theorem per_add_nonneg {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 := Int.add_nonneg h1 h2

theorem cluster_drop_strict {pStd pCand eps : Int} (h : pStd + eps <= pCand) (he : 0 < eps) :
    pStd < pCand := by
  have h1 := Int.add_lt_add_left he pStd
  rw [Int.add_zero] at h1
  exact Int.lt_of_lt_of_le h1 h

theorem cluster_drop_nonneg {pStd pCand : Int} (h : pStd <= pCand) :
    0 <= pCand - pStd := Int.sub_nonneg.mpr h

theorem moment_trace_linearity (a b c d : Int) :
    (a + c) + (b + d) = (a + b) + (c + d) := by
  rw [Int.add_assoc a c (b + d), Int.add_comm c (b + d), Int.add_assoc b d c]
  rw [Int.add_comm d c, ← Int.add_assoc a b (c + d)]

theorem sphere_deficit_identity (w s : Int) : (w - s) + s = w := by
  have hs : w - s = w + -s := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc w (-s) s, Int.add_left_neg, Int.add_zero]

theorem multibubble_isop_chain {iX pS pO : Int} (h1 : iX = pS) (h2 : pS <= pO) :
    iX <= pO := by rw [h1]; exact h2

end SphericalMultibubbleCluster
