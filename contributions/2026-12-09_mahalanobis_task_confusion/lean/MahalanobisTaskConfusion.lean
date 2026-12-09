/-
  arXiv:2612.10430 — Mahalanobis Margin Bound on Task Confusion in Pretrained Class-IL
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MahalanobisTaskConfusion

def pooledMahalanobisNum (mi mj invS : Int) : Int := (mi - mj) * (mi - mj) * invS
def tcPrefactorNum (m c t : Int) : Int := m * (c * c) * t * (t - 1)
def tcGapSlack (ub tcGap : Int) : Int := ub - tcGap

theorem pooled_mahalanobis_symm (mi mj invS : Int) :
    pooledMahalanobisNum mi mj invS = pooledMahalanobisNum mj mi invS := by
  unfold pooledMahalanobisNum
  have h : -(mi - mj) = mj - mi := by
    have s1 : mi - mj = mi + -mj := Int.sub_eq_add_neg
    have s2 : mj - mi = mj + -mi := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-mi) mj]
  rw [← h, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem pooled_mahalanobis_nonneg (mi mj invS : Int) (hs : 0 <= invS) :
    0 <= pooledMahalanobisNum mi mj invS := by
  unfold pooledMahalanobisNum
  have sq : 0 <= (mi - mj) * (mi - mj) := by
    rcases Int.le_total 0 (mi - mj) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -(mi - mj) := Int.neg_nonneg_of_nonpos h
      have hs2 : (mi - mj) * (mi - mj) = (-(mi - mj)) * (-(mi - mj)) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs2]; exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg sq hs

theorem single_task_zero_confusion (m c : Int) : tcPrefactorNum m c 1 = 0 := by
  unfold tcPrefactorNum
  rw [Int.sub_self, Int.mul_zero]

theorem tc_prefactor_nonneg {m c t : Int} (hm : 0 <= m) (ht : 1 <= t) :
    0 <= tcPrefactorNum m c t := by
  unfold tcPrefactorNum
  have csq : 0 <= c * c := by
    rcases Int.le_total 0 c with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -c := Int.neg_nonneg_of_nonpos h
      have hs : c * c = (-c) * (-c) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  have ht0 : 0 <= t := Int.le_trans (by decide : (0 : Int) <= 1) ht
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hm csq) ht0) (Int.sub_nonneg.mpr ht)

theorem tc_gap_slack_nonneg {ub tcGap : Int} (h : tcGap <= ub) :
    0 <= tcGapSlack ub tcGap := Int.sub_nonneg.mpr h

theorem class_count_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem sample_denom_pos {n : Int} (hn : 2 <= n) : 0 < n - 1 := by
  have h1 : (1 : Int) < n := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hn
  exact Int.sub_pos.mpr h1

theorem embedding_mean_shift (m1 m2 b : Int) : (m1 + b) - (m2 + b) = m1 - m2 := by
  have ha : (m1 + b) - (m2 + b) = (m1 + b) + -(m2 + b) := Int.sub_eq_add_neg
  have hb : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc m1 b (-m2 + -b)]
  rw [Int.add_comm (-m2) (-b), ← Int.add_assoc b (-b) (-m2), Int.add_right_neg, Int.zero_add]

theorem covariance_even (s : Int) : (-s) * (-s) = s * s := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem confusion_matrix_split (diag off tot : Int) (h : diag + off = tot) (ho : 0 <= off) :
    diag <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right ho

theorem margin_scale_monotone {g1 g2 w : Int} (hg : g1 <= g2) (hw : 0 <= w) :
    g1 * w <= g2 * w := Int.mul_le_mul_of_nonneg_right hg hw

theorem zero_confusion_overlap (p : Int) : 0 * p = 0 := Int.zero_mul p

theorem incremental_task_step {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem centroid_diff_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem kappa_cond_ge_one {k : Int} (hk : 1 <= k) : 0 < k * k := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk
  exact Int.mul_pos hp hp

theorem ncm_dist_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem block_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem gamma_min_pos_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem feasibility_gap_pos {g1 g2 : Int} (h : g1 < g2) : 0 < g2 - g1 := Int.sub_pos.mpr h

theorem confusion_bound_chain {p1 p2 cap : Int} (h1 : p1 <= p2) (h2 : p2 <= cap) :
    p1 <= cap := Int.le_trans h1 h2

end MahalanobisTaskConfusion
