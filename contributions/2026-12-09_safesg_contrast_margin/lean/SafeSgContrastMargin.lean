/-
  arXiv:2612.10820 — SafeSG Dual-View Scene-Graph Safety Contrast Margin & Symmetry
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SafeSgContrastMargin

def contrastGap (simHarm simBenign : Int) : Int := simHarm - simBenign

def viewScore2 (tau gLabel gCrop : Int) : Int := tau * gLabel + tau * gCrop

def avgBound2 (p1 p2 : Int) : Int := p1 + p2

def repairDrop (tau gBefore gAfter : Int) : Int := tau * gBefore - tau * gAfter

theorem contrastGap_pos_harm {h b : Int} (hlt : b < h) : 0 < contrastGap h b :=
  Int.sub_pos.mpr hlt

theorem contrastGap_neg_benign {h b : Int} (hle : h <= b) : contrastGap h b <= 0 := by
  unfold contrastGap
  rw [@Int.sub_eq_add_neg h b]
  have h1 := Int.add_le_add hle (Int.neg_le_neg (Int.le_refl b))
  rw [Int.add_right_neg] at h1
  exact h1

theorem contrastGap_zero_tie (s : Int) : contrastGap s s = 0 := Int.sub_self s

theorem contrastGap_swap (h b : Int) : contrastGap h b = -contrastGap b h := by
  unfold contrastGap
  rw [@Int.sub_eq_add_neg h b, @Int.sub_eq_add_neg b h, @Int.neg_add b (-h), Int.neg_neg, Int.add_comm (-b) h]

theorem contrastGap_mono_harm {h1 h2 b : Int} (hh : h1 <= h2) :
    contrastGap h1 b <= contrastGap h2 b := Int.sub_le_sub_right hh b

theorem contrastGap_anti_benign {h b1 b2 : Int} (hb : b1 <= b2) :
    contrastGap h b2 <= contrastGap h b1 := by
  unfold contrastGap
  rw [@Int.sub_eq_add_neg h b2, @Int.sub_eq_add_neg h b1]
  exact Int.add_le_add_left (Int.neg_le_neg hb) h

theorem viewScore2_eq_mul_sum (tau gL gC : Int) : viewScore2 tau gL gC = tau * (gL + gC) :=
  (Int.mul_add tau gL gC).symm

theorem viewScore2_antisym (tau gL gC : Int) : viewScore2 tau (-gL) (-gC) = -viewScore2 tau gL gC := by
  unfold viewScore2
  rw [Int.mul_neg, Int.mul_neg, <- @Int.neg_add (tau * gL) (tau * gC)]

theorem viewScore2_pos {tau gL gC : Int} (ht : 0 < tau) (hl : 0 < gL) (hc : 0 <= gC) :
    0 < viewScore2 tau gL gC := by
  rw [viewScore2_eq_mul_sum]
  have hs : 0 < gL + gC := by
    have h := Int.add_le_add_left hc gL
    rw [Int.add_zero] at h
    exact Int.lt_of_lt_of_le hl h
  exact Int.mul_pos ht hs

theorem viewScore2_mono_gaps {tau l1 l2 c1 c2 : Int} (ht : 0 <= tau) (hl : l1 <= l2) (hc : c1 <= c2) :
    viewScore2 tau l1 c1 <= viewScore2 tau l2 c2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left hl ht) (Int.mul_le_mul_of_nonneg_left hc ht)

theorem viewScore2_zero_tau (gL gC : Int) : viewScore2 0 gL gC = 0 := by
  unfold viewScore2
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem avgBound2_in_range {lo hi p1 p2 : Int} (h1l : lo <= p1) (h2l : lo <= p2) (h1h : p1 <= hi) (h2h : p2 <= hi) :
    2 * lo <= avgBound2 p1 p2 /\ avgBound2 p1 p2 <= 2 * hi := by
  unfold avgBound2
  rw [Int.two_mul lo, Int.two_mul hi]
  exact ⟨Int.add_le_add h1l h2l, Int.add_le_add h1h h2h⟩

theorem avgBound2_comm (p1 p2 : Int) : avgBound2 p1 p2 = avgBound2 p2 p1 := Int.add_comm p1 p2

theorem avgBound2_symm_complement (p1 p2 s : Int) :
    avgBound2 p1 p2 + avgBound2 (s - p1) (s - p2) = 2 * s := by
  unfold avgBound2
  have h1 : p1 + (s - p1) = s := by
    rw [@Int.sub_eq_add_neg s p1, Int.add_comm s (-p1), <- Int.add_assoc p1 (-p1) s, Int.add_right_neg, Int.zero_add]
  have h2 : p2 + (s - p2) = s := by
    rw [@Int.sub_eq_add_neg s p2, Int.add_comm s (-p2), <- Int.add_assoc p2 (-p2) s, Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc p1 p2 ((s - p1) + (s - p2)), Int.add_comm p2 ((s - p1) + (s - p2))]
  rw [Int.add_assoc (s - p1) (s - p2) p2, Int.add_comm (s - p2) p2, h2]
  rw [<- Int.add_assoc p1 (s - p1) s, h1, <- Int.two_mul s]

theorem repairDrop_eq_mul (tau gB gA : Int) : repairDrop tau gB gA = tau * (gB - gA) :=
  (Int.mul_sub tau gB gA).symm

theorem repairDrop_nonneg {tau gB gA : Int} (ht : 0 <= tau) (hg : gA <= gB) :
    0 <= repairDrop tau gB gA := by
  rw [repairDrop_eq_mul]
  exact Int.mul_nonneg ht (Int.sub_nonneg_of_le hg)

theorem repairDrop_pos {tau gB gA : Int} (ht : 0 < tau) (hg : gA < gB) :
    0 < repairDrop tau gB gA := by
  rw [repairDrop_eq_mul]
  exact Int.mul_pos ht (Int.sub_pos.mpr hg)

theorem repairDrop_zero_same (tau g : Int) : repairDrop tau g g = 0 := by
  rw [repairDrop_eq_mul, Int.sub_self, Int.mul_zero]

theorem repairDrop_mono_tau {t1 t2 gB gA : Int} (hg : gA <= gB) (ht : t1 <= t2) :
    repairDrop t1 gB gA <= repairDrop t2 gB gA := by
  rw [repairDrop_eq_mul, repairDrop_eq_mul]
  exact Int.mul_le_mul_of_nonneg_right ht (Int.sub_nonneg_of_le hg)

theorem repairDrop_add (tau g1 g2 g3 : Int) :
    repairDrop tau g1 g3 = repairDrop tau g1 g2 + repairDrop tau g2 g3 := by
  unfold repairDrop
  rw [@Int.sub_eq_add_neg (tau * g1) (tau * g3), @Int.sub_eq_add_neg (tau * g1) (tau * g2), @Int.sub_eq_add_neg (tau * g2) (tau * g3)]
  rw [Int.add_assoc (tau * g1) (-(tau * g2)) (tau * g2 + -(tau * g3)), <- Int.add_assoc (-(tau * g2)) (tau * g2) (-(tau * g3))]
  rw [Int.add_left_neg, Int.zero_add]

end SafeSgContrastMargin
