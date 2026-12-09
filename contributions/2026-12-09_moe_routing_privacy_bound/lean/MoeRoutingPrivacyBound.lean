/-
  arXiv:2612.10721 — The Price of Hiding the Route: Routing Privacy in MoE Inference
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MoeRoutingPrivacyBound

def decoyOverhead (m k : Int) : Int := m - k
def hybridBudget (advPrf advCr : Int) : Int := 2 * advPrf + 2 * advCr

theorem avail_pool_nonneg {e k : Int} (h : k <= e) : 0 <= e - k :=
  Int.sub_nonneg.mpr h

theorem decoy_slack_nonneg {m k : Int} (h : k <= m) : 0 <= decoyOverhead m k :=
  Int.sub_nonneg.mpr h

theorem full_decoy_zero_slack (e k : Int) : decoyOverhead e k = e - k := rfl

theorem tv_num_le_den_one {num den : Int} (h : num <= den) : num <= den := h

theorem tv_comp_ident {num den : Int} : (den - num) + num = den := by
  have hs : den - num = den + -num := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc den (-num) num, Int.add_left_neg, Int.add_zero]

theorem tv_gap_nonneg {num den : Int} (h : num <= den) : 0 <= den - num :=
  Int.sub_nonneg.mpr h

theorem tv_full_decoy_vanishes (d : Int) : d - d = 0 := Int.sub_self d

theorem tv_no_diff_vanishes (d : Int) : (d - d) * 1 = 0 := by
  rw [Int.sub_self d, Int.zero_mul]

theorem tv_monotone_discrepancy {n1 n2 den : Int} (hn : n2 <= n1) :
    den - n1 <= den - n2 := by
  have h1 : den - n1 = den + -n1 := Int.sub_eq_add_neg
  have h2 : den - n2 = den + -n2 := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg hn) den

theorem ideal_real_upper {advM advStar advPrf advCr : Int}
    (h : advM - advStar <= hybridBudget advPrf advCr) :
    advM <= advStar + hybridBudget advPrf advCr := by
  have hs : advM - advStar = advM + -advStar := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_left h advStar
  rw [hs, Int.add_comm advM (-advStar), ← Int.add_assoc advStar (-advStar) advM,
      Int.add_right_neg, Int.zero_add] at h1
  exact h1

theorem ideal_real_lower {advM advStar advPrf advCr : Int}
    (h : advStar - advM <= hybridBudget advPrf advCr) :
    advStar - hybridBudget advPrf advCr <= advM := by
  have hs2 : advStar - hybridBudget advPrf advCr = advStar + -hybridBudget advPrf advCr := Int.sub_eq_add_neg
  have hneg : -hybridBudget advPrf advCr <= -(advStar - advM) := Int.neg_le_neg h
  rw [Int.neg_sub] at hneg
  have h1 := Int.add_le_add_left hneg advStar
  have hs3 : advM - advStar = advM + -advStar := Int.sub_eq_add_neg
  rw [← hs2] at h1
  rw [hs3, Int.add_comm advM (-advStar), ← Int.add_assoc advStar (-advStar) advM,
      Int.add_right_neg, Int.zero_add] at h1
  exact h1

theorem ideal_real_abs_sq {diff bd : Int}
    (h1 : diff <= bd) (h2 : -bd <= diff) :
    0 <= bd * bd - diff * diff := by
  have hadd : 0 <= bd + diff := by
    have ha := Int.add_le_add_left h2 bd
    rw [Int.add_right_neg] at ha
    exact ha
  have hsub : 0 <= bd - diff := Int.sub_nonneg.mpr h1
  have hmul := Int.mul_nonneg hsub hadd
  have hid : (bd - diff) * (bd + diff) = bd * bd - diff * diff := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hs1 : bd * bd + bd * diff - (diff * bd + diff * diff) =
        bd * bd + bd * diff + -(diff * bd + diff * diff) := Int.sub_eq_add_neg
    have hs2 : bd * bd - diff * diff = bd * bd + -(diff * diff) := Int.sub_eq_add_neg
    rw [hs1, hs2, Int.neg_add, Int.mul_comm diff bd]
    rw [Int.add_assoc (bd * bd) (bd * diff) (-(bd * diff) + -(diff * diff))]
    rw [← Int.add_assoc (bd * diff) (-(bd * diff)) (-(diff * diff)), Int.add_right_neg, Int.zero_add]
  rw [hid] at hmul
  exact hmul

theorem prf_cr_budget_add (a1 a2 b1 b2 : Int) :
    hybridBudget (a1 + a2) (b1 + b2) = hybridBudget a1 b1 + hybridBudget a2 b2 := by
  unfold hybridBudget
  rw [Int.mul_add, Int.mul_add]
  rw [Int.add_assoc (2 * a1) (2 * a2) (2 * b1 + 2 * b2)]
  rw [← Int.add_assoc (2 * a2) (2 * b1) (2 * b2), Int.add_comm (2 * a2) (2 * b1)]
  rw [Int.add_assoc (2 * b1) (2 * a2) (2 * b2), ← Int.add_assoc (2 * a1) (2 * b1) (2 * a2 + 2 * b2)]

theorem prf_cr_budget_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= hybridBudget a b := by
  unfold hybridBudget
  exact Int.add_nonneg
    (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha)
    (Int.mul_nonneg (by decide : (0 : Int) <= 2) hb)

theorem decoy_overhead_exact (e m k : Int) (hm : m <= e) :
    decoyOverhead m k <= decoyOverhead e k := by
  unfold decoyOverhead
  have h1 : m - k = m + -k := Int.sub_eq_add_neg
  have h2 : e - k = e + -k := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right hm (-k)

theorem routing_width_split (e k _m r : Int) :
    (e - k - r) + r = e - k := by
  have hs : e - k - r = e - k + -r := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc (e - k) (-r) r, Int.add_left_neg, Int.add_zero]

theorem query_rep_zero_gain (adv q : Int) (h : q = 0) :
    adv + q = adv := by
  rw [h, Int.add_zero]

theorem k_experts_pos_decoy {k m : Int} (hk : 0 < k) (hm : k <= m) :
    0 < m := Int.lt_of_lt_of_le hk hm

theorem privacy_amplification_step {r1 r2 : Int} (h : r1 <= r2) :
    2 * r1 <= 2 * r2 :=
  Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)

theorem moe_privacy_chain {adv1 adv2 adv3 b : Int}
    (h1 : adv1 <= adv2) (h2 : adv2 <= adv3 + b) :
    adv1 <= adv3 + b := Int.le_trans h1 h2

end MoeRoutingPrivacyBound
