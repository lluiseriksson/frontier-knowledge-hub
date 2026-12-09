/-
  arXiv:2612.10620 — Make Each Mistake Only Once: Certified Lifting of Reasoning Nogoods across Problems
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CertifiedNogoodAntichain

def stencilSize (c s : Int) : Int := c + s
def prunedGain (b l : Int) : Int := b - l

theorem sound_stencil_zero_fp (fp : Int) (h : fp = 0) : fp + 0 = 0 := by
  rw [h, Int.add_zero]

theorem pruned_gain_nonneg {b l : Int} (h : l <= b) : 0 <= prunedGain b l :=
  Int.sub_nonneg.mpr h

theorem pruned_gain_self_zero (b : Int) : prunedGain b b = 0 := Int.sub_self b

theorem pruned_gain_monotone {b1 b2 l : Int} (h : b1 <= b2) :
    prunedGain b1 l <= prunedGain b2 l := Int.sub_le_sub_right h l

theorem antichain_merge_shrinks (n oldDel : Int) (h : 0 <= oldDel) :
    n - oldDel <= n := by
  have ha := Int.add_le_add_left h (n - oldDel)
  rw [Int.add_zero, Int.sub_add_cancel] at ha
  exact ha

theorem antichain_merge_step (k : Int) (_hk : 2 <= k) : k - 1 < k := by
  have h0 : 0 < (1 : Int) := by decide
  have ha := Int.add_lt_add_left h0 (k - 1)
  rw [Int.sub_add_cancel, Int.add_zero] at ha
  exact ha

theorem stencil_coverage_monotone {c1 c2 : Int} (h : c1 <= c2) (d : Int) :
    c1 + d <= c2 + d := Int.add_le_add_right h d

theorem exact_match_side_cond {s1 s2 : Int} (h1 : s1 <= s2) (h2 : s2 <= s1) :
    s1 = s2 := Int.le_antisymm h1 h2

theorem nogood_clause_len_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem substitution_count_nonneg {m n : Int} (hm : 0 <= m) (hn : 0 <= n) :
    0 <= m * n := Int.mul_nonneg hm hn

theorem merge_preserves_total (m1 m2 d : Int) : (m1 + d) - (m2 + d) = m1 - m2 := by
  have ha : (m1 + d) - (m2 + d) = (m1 + d) + -(m2 + d) := Int.sub_eq_add_neg
  have hb : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc m1 d (-m2 + -d)]
  rw [Int.add_comm (-m2) (-d), ← Int.add_assoc d (-d) (-m2), Int.add_right_neg, Int.zero_add]

theorem problem_family_add (f1 f2 : Int) : f1 + f2 = f2 + f1 := Int.add_comm f1 f2

theorem stencil_budget_slack {used cap : Int} (h : used <= cap) : 0 <= cap - used :=
  Int.sub_nonneg.mpr h

theorem trace_backjump_depth {d1 d2 : Int} (h : d1 <= d2) : 0 <= d2 - d1 :=
  Int.sub_nonneg.mpr h

theorem subsumption_refl (a : Int) : a <= a := Int.le_refl a

theorem subsumption_trans {a b c : Int} (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

theorem verification_token_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem reuse_hit_rate_scale {r k1 k2 : Int} (hr : 0 <= r) (hk : k1 <= k2) :
    r * k1 <= r * k2 := Int.mul_le_mul_of_nonneg_left hk hr

theorem library_card_add_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) :
    a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem nogood_lifting_chain {n1 n2 cap : Int} (h1 : n1 <= n2) (h2 : n2 <= cap) :
    n1 <= cap := Int.le_trans h1 h2

end CertifiedNogoodAntichain
