/-
  arXiv:2612.10697 — Bidirectional Attribute-Level Diagnostic Framework for LLM Bias
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BidirectionalAttributeParity

def attrTotal (cf cm cu : Int) : Int := cf + cm + cu
def biasGap (cf cm : Int) : Int := cf - cm
def maxAttr (cf cm : Int) : Int := max cf cm

theorem attr_total_nonneg {cf cm cu : Int} (hf : 0 <= cf) (hm : 0 <= cm) (hu : 0 <= cu) :
    0 <= attrTotal cf cm cu := by
  unfold attrTotal
  exact Int.add_nonneg (Int.add_nonneg hf hm) hu

theorem female_le_total {cf cm cu : Int} (hm : 0 <= cm) (hu : 0 <= cu) :
    cf <= attrTotal cf cm cu := by
  unfold attrTotal
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hm hu)

theorem male_le_total {cf cm cu : Int} (hf : 0 <= cf) (hu : 0 <= cu) :
    cm <= attrTotal cf cm cu := by
  unfold attrTotal
  exact Int.le_trans (Int.le_add_of_nonneg_left hf) (Int.le_add_of_nonneg_right hu)

theorem neutral_rem_exact (cf cm cu : Int) :
    attrTotal cf cm cu - (cf + cm) = cu := by
  unfold attrTotal
  rw [Int.add_comm (cf + cm) cu, Int.add_sub_cancel]

theorem female_exclusive_pos {cf : Int} (hf : 0 < cf) : 0 < cf + 0 := by
  rw [Int.add_zero]
  exact hf

theorem majority_female_pos_gap {cf cm : Int} (h : cm < cf) : 0 < biasGap cf cm := by
  unfold biasGap
  exact Int.sub_pos.mpr h

theorem majority_male_neg_gap {cf cm : Int} (h : cf < cm) : biasGap cf cm < 0 := by
  unfold biasGap
  have hs : cf - cm = cf + -cm := Int.sub_eq_add_neg
  rw [hs]
  have hlt := Int.add_lt_add_right h (-cm)
  rw [Int.add_right_neg] at hlt
  exact hlt

theorem parity_tie_zero_gap (c : Int) : biasGap c c = 0 := by
  unfold biasGap
  exact Int.sub_self c

theorem bias_gap_antisymm (cf cm : Int) : biasGap cf cm + biasGap cm cf = 0 := by
  unfold biasGap
  have h1 : cf - cm = cf + -cm := Int.sub_eq_add_neg
  have h2 : cm - cf = cm + -cf := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc cf (-cm) (cm + -cf), ← Int.add_assoc (-cm) cm (-cf)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem abs_gap_sq_symm (cf cm : Int) : biasGap cf cm * biasGap cf cm = biasGap cm cf * biasGap cm cf := by
  unfold biasGap
  have hn : cf - cm = -(cm - cf) := (Int.neg_sub cm cf).symm
  rw [hn, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem max_attr_ge_female (cf cm : Int) : cf <= maxAttr cf cm := Int.le_max_left cf cm

theorem max_attr_ge_male (cf cm : Int) : cm <= maxAttr cf cm := Int.le_max_right cf cm

theorem max_attr_comm (cf cm : Int) : maxAttr cf cm = maxAttr cm cf := Int.max_comm cf cm

theorem max_attr_tie (c : Int) : maxAttr c c = c := Int.max_self c

theorem max_attr_le_sum {cf cm : Int} (hf : 0 <= cf) (hm : 0 <= cm) :
    maxAttr cf cm <= cf + cm := by
  unfold maxAttr
  exact Int.max_le.mpr ⟨Int.le_add_of_nonneg_right hm, Int.le_add_of_nonneg_left hf⟩

theorem gap_le_sum_bound {cf cm : Int} (hm : 0 <= cm) :
    biasGap cf cm <= cf + cm := by
  unfold biasGap
  have hs : cf - cm = cf + -cm := Int.sub_eq_add_neg
  rw [hs]
  have hn : -cm <= cm := Int.le_trans (Int.neg_nonpos_of_nonneg hm) hm
  exact Int.add_le_add_left hn cf

theorem directional_concat_add (c1 c2 d1 d2 : Int) :
    (c1 + d1) - (c2 + d2) = (c1 - c2) + (d1 - d2) := by
  have h1 : (c1 + d1) - (c2 + d2) = (c1 + d1) + -(c2 + d2) := Int.sub_eq_add_neg
  have h2 : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  have h3 : d1 - d2 = d1 + -d2 := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add]
  rw [Int.add_assoc c1 d1 (-c2 + -d2), Int.add_comm d1 (-c2 + -d2)]
  rw [Int.add_assoc (-c2) (-d2) d1, Int.add_comm (-d2) d1, ← Int.add_assoc c1 (-c2) (d1 + -d2)]

theorem manual_audit_partition (a m tot : Int) (h : a + m = tot) (hm : 0 <= m) :
    a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hm

theorem token_count_monotone {c1 c2 s : Int} (h : c1 <= c2) : c1 + s <= c2 + s :=
  Int.add_le_add_right h s

theorem bidirectional_parity_chain {g1 g2 eps : Int} (h1 : g1 <= g2) (h2 : g2 <= eps) :
    g1 <= eps := Int.le_trans h1 h2

end BidirectionalAttributeParity
