/-
  arXiv:2612.10782 — Reliability-Aware Interval Verifier Audit & DP Envelope Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace IntervalVerifierAuditDp

def calGap (s a b : Int) : Int := s - a - b
def auditCost (len kappa q n1 n0 s : Int) : Int := (len + kappa) * (q * n1 + (s - q) * n0)
def dpCap (cost q k : Int) : Int := cost + q * k

theorem cal_gap_nonneg {s a b : Int} (h : a + b <= s) : 0 <= calGap s a b := by
  unfold calGap
  rw [Int.sub_sub]
  exact Int.sub_nonneg.mpr h

theorem cal_gap_pos {s a b : Int} (h : a + b < s) : 0 < calGap s a b := by
  unfold calGap
  rw [Int.sub_sub]
  exact Int.sub_pos.mpr h

theorem cal_gap_symm (s a b : Int) : calGap s a b = calGap s b a := by
  unfold calGap
  rw [Int.sub_sub, Int.sub_sub, Int.add_comm a b]

theorem cal_gap_tp_tn_sum (s a b : Int) :
    (s - b) + (s - a) = s + calGap s a b := by
  unfold calGap
  rw [Int.sub_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [← Int.add_assoc (s + -b) s (-a)]
  rw [Int.add_assoc s (-b) s, Int.add_comm (-b) s, ← Int.add_assoc s s (-b)]
  rw [Int.add_assoc (s + s) (-b) (-a), Int.add_comm (-b) (-a), Int.add_assoc s s (-a + -b)]

theorem cal_gap_antitone {s a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    calGap s a2 b2 <= calGap s a1 b1 := by
  unfold calGap
  rw [Int.sub_sub, Int.sub_sub]
  exact Int.sub_le_sub_left (Int.add_le_add ha hb) s

theorem cal_gap_zero_error (s : Int) : calGap s 0 0 = s := by
  unfold calGap
  rw [Int.sub_zero, Int.sub_zero]

theorem cal_gap_symmetric_cutoff (s : Int) : calGap (s + s) s s = 0 := by
  unfold calGap
  rw [Int.add_sub_cancel, Int.sub_self]

theorem audit_cost_nonneg {len kappa q n1 n0 s : Int}
    (hlen : 0 <= len + kappa) (hq0 : 0 <= q) (hqs : q <= s) (hn1 : 0 <= n1) (hn0 : 0 <= n0) :
    0 <= auditCost len kappa q n1 n0 s := by
  unfold auditCost
  have h1 : 0 <= q * n1 := Int.mul_nonneg hq0 hn1
  have h2 : 0 <= (s - q) * n0 := Int.mul_nonneg (Int.sub_nonneg.mpr hqs) hn0
  exact Int.mul_nonneg hlen (Int.add_nonneg h1 h2)

theorem audit_cost_monotone_len {len1 len2 kappa q n1 n0 s : Int}
    (hle : len1 <= len2) (hq0 : 0 <= q) (hqs : q <= s) (hn1 : 0 <= n1) (hn0 : 0 <= n0) :
    auditCost len1 kappa q n1 n0 s <= auditCost len2 kappa q n1 n0 s := by
  unfold auditCost
  have h1 : 0 <= q * n1 + (s - q) * n0 :=
    Int.add_nonneg (Int.mul_nonneg hq0 hn1) (Int.mul_nonneg (Int.sub_nonneg.mpr hqs) hn0)
  exact Int.mul_le_mul_of_nonneg_right (Int.add_le_add_right hle kappa) h1

theorem audit_cost_equal_repeats (len kappa q n s : Int) :
    auditCost len kappa q n n s = (len + kappa) * (s * n) := by
  unfold auditCost
  rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm q s, Int.add_sub_cancel]

theorem audit_cost_q_zero (len kappa n1 n0 s : Int) :
    auditCost len kappa 0 n1 n0 s = (len + kappa) * (s * n0) := by
  unfold auditCost
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem audit_cost_q_full (len kappa n1 n0 s : Int) :
    auditCost len kappa s n1 n0 s = (len + kappa) * (s * n1) := by
  unfold auditCost
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem audit_cost_q_diff (len kappa q n1 n0 s : Int) :
    auditCost len kappa q n1 n0 s - auditCost len kappa 0 n1 n0 s =
      (len + kappa) * (q * (n1 - n0)) := by
  rw [audit_cost_q_zero]
  unfold auditCost
  rw [← Int.mul_sub]
  have h : q * n1 + (s - q) * n0 - s * n0 = q * (n1 - n0) := by
    rw [Int.sub_mul s q n0]
    have hs1 : s * n0 - q * n0 = s * n0 + -(q * n0) := Int.sub_eq_add_neg
    have hs2 : q * n1 + (s * n0 + -(q * n0)) - s * n0 = q * n1 + (s * n0 + -(q * n0)) + -(s * n0) :=
      Int.sub_eq_add_neg
    rw [hs1, hs2]
    rw [Int.add_comm (s * n0) (-(q * n0)), ← Int.add_assoc (q * n1) (-(q * n0)) (s * n0)]
    rw [Int.add_assoc (q * n1 + -(q * n0)) (s * n0) (-(s * n0)), Int.add_right_neg, Int.add_zero]
    have hs3 : q * n1 + -(q * n0) = q * n1 - q * n0 := (Int.sub_eq_add_neg).symm
    rw [hs3, ← Int.mul_sub q n1 n0]
  rw [h]

theorem audit_cost_monotone_n1 {len kappa q n1a n1b n0 s : Int}
    (hlen : 0 <= len + kappa) (hq0 : 0 <= q) (hn : n1a <= n1b) :
    auditCost len kappa q n1a n0 s <= auditCost len kappa q n1b n0 s := by
  unfold auditCost
  have hm : q * n1a <= q * n1b := Int.mul_le_mul_of_nonneg_left hn hq0
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hm ((s - q) * n0)) hlen

theorem audit_cost_monotone_n0 {len kappa q n1 n0a n0b s : Int}
    (hlen : 0 <= len + kappa) (hqs : q <= s) (hn : n0a <= n0b) :
    auditCost len kappa q n1 n0a s <= auditCost len kappa q n1 n0b s := by
  unfold auditCost
  have hm : (s - q) * n0a <= (s - q) * n0b := Int.mul_le_mul_of_nonneg_left hn (Int.sub_nonneg.mpr hqs)
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hm (q * n1)) hlen

theorem audit_cost_zero_span (q n1 n0 s : Int) :
    auditCost 0 0 q n1 n0 s = 0 := by
  unfold auditCost
  rw [Int.add_zero, Int.zero_mul]

theorem audit_cost_add_lengths (l1 l2 kappa q n1 n0 s : Int) :
    auditCost (l1 + l2) kappa q n1 n0 s =
      l1 * (q * n1 + (s - q) * n0) + auditCost l2 kappa q n1 n0 s := by
  unfold auditCost
  rw [Int.add_assoc l1 l2 kappa, Int.add_mul]

theorem dp_cap_ge_cost {cost q k : Int} (hq : 0 <= q) (hk : 0 <= k) :
    cost <= dpCap cost q k := by
  unfold dpCap
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hq hk)

theorem dp_cap_zero_prior (cost k : Int) : dpCap cost 0 k = cost := by
  unfold dpCap
  rw [Int.zero_mul, Int.add_zero]

theorem dp_envelope_min_split {u uL uR cap : Int}
    (h1 : u <= uL + uR) (_h2 : u <= cap) :
    u <= uL + uR := h1

end IntervalVerifierAuditDp
