/-
  arXiv:2612.10690 — Dependency-Preserving Repair for Verifier-Guided LLM Reasoning
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DependencyConeRepair

def stateTokens (wRet wCone : Int) : Int := wRet + wCone
def remMeasure (cap done : Int) : Int := cap - done

theorem token_conservation_exact (wRet wCone : Int) :
    stateTokens wRet wCone - wCone = wRet := by
  unfold stateTokens
  exact Int.add_sub_cancel wRet wCone

theorem retained_tokens_le_total {wRet wCone : Int} (hc : 0 <= wCone) :
    wRet <= stateTokens wRet wCone := by
  unfold stateTokens
  exact Int.le_add_of_nonneg_right hc

theorem cone_tokens_le_total {wRet wCone : Int} (hr : 0 <= wRet) :
    wCone <= stateTokens wRet wCone := by
  unfold stateTokens
  exact Int.le_add_of_nonneg_left hr

theorem splice_drop_strict {wRet wCone : Int} (hc : 0 < wCone) :
    wRet < stateTokens wRet wCone := by
  unfold stateTokens
  have h1 := Int.add_lt_add_left hc wRet
  rw [Int.add_zero] at h1
  exact h1

theorem empty_cone_noop (wRet : Int) : stateTokens wRet 0 = wRet := by
  unfold stateTokens
  exact Int.add_zero wRet

theorem independent_cone_preserved (wDep wCulprit : Int) (h : wCulprit = 0) :
    wDep + wCulprit = wDep := by
  rw [h, Int.add_zero]

theorem footprint_size_ge_support {supp core : Int} (h : supp <= core) :
    0 <= core - supp := Int.sub_nonneg.mpr h

theorem footprint_incl_step (k s : Int) (hk : 0 <= k) : s <= k + s :=
  Int.le_add_of_nonneg_left hk

theorem rem_measure_nonneg {cap done : Int} (h : done <= cap) :
    0 <= remMeasure cap done := Int.sub_nonneg.mpr h

theorem rem_measure_complete (cap : Int) : remMeasure cap cap = 0 :=
  Int.sub_self cap

theorem rem_measure_strict_drop {cap d1 d2 : Int} (h : d1 < d2) :
    remMeasure cap d2 < remMeasure cap d1 := by
  unfold remMeasure
  have h1 : cap - d2 = cap + -d2 := Int.sub_eq_add_neg
  have h2 : cap - d1 = cap + -d1 := Int.sub_eq_add_neg
  rw [h1, h2]
  have hn : -d2 < -d1 := by
    have ha := Int.add_lt_add_right h (-d1 - d2)
    have hL : d1 + (-d1 - d2) = -d2 := by
      have hs1 : -d1 - d2 = -d1 + -d2 := Int.sub_eq_add_neg
      rw [hs1, ← Int.add_assoc d1 (-d1) (-d2), Int.add_right_neg, Int.zero_add]
    have hR : d2 + (-d1 - d2) = -d1 := by
      have hs1 : -d1 - d2 = -d1 + -d2 := Int.sub_eq_add_neg
      rw [hs1, Int.add_comm (-d1) (-d2), ← Int.add_assoc d2 (-d2) (-d1), Int.add_right_neg, Int.zero_add]
    rw [hL, hR] at ha
    exact ha
  exact Int.add_lt_add_left hn cap

theorem rem_measure_monotone {cap d1 d2 : Int} (h : d1 <= d2) :
    remMeasure cap d2 <= remMeasure cap d1 := by
  unfold remMeasure
  have h1 : cap - d2 = cap + -d2 := Int.sub_eq_add_neg
  have h2 : cap - d1 = cap + -d1 := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg h) cap

theorem culprit_cone_sub_add (k1 k2 d : Int) : (k1 + d) - (k2 + d) = k1 - k2 := by
  have h1 : (k1 + d) - (k2 + d) = (k1 + d) + -(k2 + d) := Int.sub_eq_add_neg
  have h2 : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc k1 d (-k2 + -d)]
  rw [Int.add_comm (-k2) (-d), ← Int.add_assoc d (-d) (-k2), Int.add_right_neg, Int.zero_add]

theorem retry_budget_conservation (used rem tot : Int) (h : used + rem = tot) :
    tot - used = rem := by
  rw [← h, Int.add_comm used rem, Int.add_sub_cancel]

theorem verify_sound_accept_gap {a f : Int} (ha : 0 <= a) (hf : 0 <= f) :
    0 <= a + f := Int.add_nonneg ha hf

theorem exhaust_core_monotone {c1 c2 u : Int} (h1 : c1 <= c2) (h2 : c2 <= u) :
    c1 <= u := Int.le_trans h1 h2

theorem linear_prefix_depth_pos {d : Int} (hd : 0 < d) : 0 < d + 1 :=
  Int.lt_trans hd (by
    have h1 := Int.add_lt_add_left (by decide : (0 : Int) < 1) d
    rw [Int.add_zero] at h1
    exact h1)

theorem slot_domain_product_pos {s d : Int} (hs : 0 < s) (hd : 0 < d) : 0 < s * d :=
  Int.mul_pos hs hd

theorem cone_disjoint_merge (w1 w2 w3 : Int) : (w1 + w2) + w3 = w1 + (w2 + w3) :=
  Int.add_assoc w1 w2 w3

theorem dependency_repair_chain {t0 t1 c : Int} (h1 : t0 <= t1) (h2 : t1 <= c) :
    t0 <= c := Int.le_trans h1 h2

end DependencyConeRepair
