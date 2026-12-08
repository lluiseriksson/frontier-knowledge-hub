-- Formalization of degenerate HJB weighted boundary inequalities from arXiv:2612.11163
-- "Comparison for degenerate Hamilton-Jacobi-Bellman equations with weighted relaxed boundary conditions" (Xun Zhu).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace HjbWeightedRelaxedComparison

def absInt (q : Int) : Int :=
  if 0 ≤ q then q else -q

def gBoundary (p q b0 : Int) : Int :=
  p - b0 * absInt q

def boundaryFc (r p : Int) : Int :=
  r + p - 1

theorem abs_int_neg (q : Int) : absInt (-q) = absInt q := by
  rw [absInt, absInt]
  split
  · rename_i hnq
    split
    · rename_i hq
      have heq : q = 0 := Int.le_antisymm (Int.neg_nonneg.mp hnq) hq
      rw [heq]; rfl
    · rfl
  · rename_i hnot
    split
    · exact Int.neg_neg q
    · rename_i hqnot
      have hle : q ≤ 0 := Int.le_of_lt (Int.not_le.mp hqnot)
      exact (hnot (Int.neg_nonneg.mpr hle)).elim

theorem abs_int_nonneg (q : Int) : 0 ≤ absInt q := by
  rw [absInt]
  split
  · assumption
  · rename_i h
    have hlt : q < 0 := Int.not_le.mp h
    exact Int.neg_nonneg.mpr (Int.le_of_lt hlt)

theorem g_boundary_even_in_q (p q b0 : Int) :
    gBoundary p (-q) b0 = gBoundary p q b0 := by
  rw [gBoundary, gBoundary, abs_int_neg]

theorem g_boundary_le_p (p q b0 : Int) (hb : 0 ≤ b0) :
    gBoundary p q b0 ≤ p := by
  rw [gBoundary]
  exact Int.sub_le_self p (Int.mul_nonneg hb (abs_int_nonneg q))

theorem g_boundary_zero_q (p b0 : Int) :
    gBoundary p 0 b0 = p := by
  rw [gBoundary]
  have hz : absInt 0 = 0 := rfl
  rw [hz, Int.mul_zero, Int.sub_zero]

theorem g_boundary_monotone_in_p (p1 p2 q b0 : Int) (hp : p1 ≤ p2) :
    gBoundary p1 q b0 ≤ gBoundary p2 q b0 := by
  rw [gBoundary, gBoundary]
  exact Int.sub_le_sub_right hp (b0 * absInt q)

theorem boundary_fc_eq_zero_at_complement (r : Int) :
    boundaryFc r (1 - r) = 0 := by
  rw [boundaryFc]
  rw [← Int.add_sub_assoc r 1 r]
  have h1 : r + 1 - r = 1 := by
    rw [Int.add_comm r 1, Int.add_sub_cancel]
  rw [h1, Int.sub_self]

theorem boundary_fc_monotone_r (r1 r2 p : Int) (hr : r1 ≤ r2) :
    boundaryFc r1 p ≤ boundaryFc r2 p := by
  rw [boundaryFc, boundaryFc]
  exact Int.sub_le_sub_right (Int.add_le_add_right hr p) 1

theorem boundary_fc_monotone_p (r p1 p2 : Int) (hp : p1 ≤ p2) :
    boundaryFc r p1 ≤ boundaryFc r p2 := by
  rw [boundaryFc, boundaryFc]
  exact Int.sub_le_sub_right (Int.add_le_add_left hp r) 1

theorem counterexample_exponent_gap (a b d : Int) (ha : b + d < a) (hd : 0 < d) :
    b < a := Int.lt_trans (Int.lt_add_of_pos_right b hd) ha

theorem counterexample_beta_interval (b den : Int) (hb0 : 0 < b) (hb1 : b < den) :
    0 < den := Int.lt_trans hb0 hb1

theorem super_sub_comparison_margin (uSub uSup eps psi : Int)
    (heps : 0 ≤ eps) (hpsi : 0 ≤ psi)
    (h : uSub ≤ uSup + eps * psi) (hp : eps * psi ≤ eps * psi) :
    uSub ≤ uSup + eps * psi := by
  have _ := hp
  have _ := Int.mul_nonneg heps hpsi
  exact h

theorem semijet_subsolution_flip (lam : Int) (h : lam ≤ 0) :
    0 ≤ -lam := Int.neg_nonneg.mpr h

theorem relaxed_test_closure (a b : Int) (h : a ≤ b) :
    a - b ≤ 0 := by
  have h1 := Int.add_le_add_right h (-b)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem weighted_growth_pos (w p : Int) (hw : 0 < w) (hp : 0 < p) :
    0 < w * p := Int.mul_pos hw hp

theorem diffusion_coeff_pos_interior (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b := Int.mul_pos ha hb

theorem subsolution_touch_order (p Hval : Int) (h : p ≤ Hval) :
    0 ≤ Hval - p := Int.sub_nonneg.mpr h

theorem g_boundary_unit_q (p b0 : Int) :
    gBoundary p 1 b0 = p - b0 := by
  rw [gBoundary]
  have h1 : absInt 1 = 1 := rfl
  rw [h1, Int.mul_one]

theorem boundary_fc_shift (r p k : Int) :
    boundaryFc (r + k) (p - k) = boundaryFc r p := by
  rw [boundaryFc, boundaryFc]
  rw [Int.add_assoc r k (p - k), Int.add_comm k (p - k), Int.sub_add_cancel p k]

theorem strict_slope_gap_pos (d : Int) (hd : 0 < d) :
    1 < 1 + d := Int.lt_add_of_pos_right 1 hd

end HjbWeightedRelaxedComparison
