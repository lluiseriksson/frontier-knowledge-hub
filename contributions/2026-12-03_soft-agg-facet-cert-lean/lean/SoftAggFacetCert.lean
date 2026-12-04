/-
Wave RW Item 5 — arXiv:2612.00507 [cs.DB]
Original paper: Jiacheng Ding, Xiaofei Zhang,
  "Beyond Global Top-k: Certified Soft Aggregation over Semantic Facets"
Our constructive formalization: exact certified interval enclosure for soft semantic-facet
aggregation under bounded unretrieved tail weight wRem >= 0 and score range [lo, hi],
plus exact interval-width proportionality to wRem.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem soft_agg_certified_bounds (sK sRem wRem lo hi : Int)
    (hlo : lo * wRem ≤ sRem) (hhi : sRem ≤ hi * wRem) :
    sK + lo * wRem ≤ sK + sRem ∧ sK + sRem ≤ sK + hi * wRem := by
  exact ⟨by omega, by omega⟩

theorem soft_agg_interval_width_exact (sK wRem lo hi : Int) :
    (sK + hi * wRem) - (sK + lo * wRem) = (hi - lo) * wRem := by
  rw [Int.sub_mul]
  omega

theorem soft_agg_width_shrinks (w1 w2 lo hi : Int) (hle : lo ≤ hi) (hw : w1 ≤ w2) :
    (hi - lo) * w1 ≤ (hi - lo) * w2 := by
  have h : 0 ≤ (hi - lo) * (w2 - w1) := Int.mul_nonneg (by omega) (by omega)
  rw [Int.mul_sub] at h
  omega

#print axioms soft_agg_certified_bounds
#print axioms soft_agg_interval_width_exact
#print axioms soft_agg_width_shrinks

theorem soft_agg_facet_kernel : (34 + 5 * 2 : Int) - (34 + 1 * 2) = (5 - 1) * 2 := rfl
#print axioms soft_agg_facet_kernel
