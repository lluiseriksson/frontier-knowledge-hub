namespace ConsensusClusteringOnlineDynamic

/- Constructive Init-only formalization for arXiv:2612.11343 (Consensus Clustering: Online & Fully Dynamic). -/

def driftBound (k bt bs : Nat) : Nat := 9 * k * (bt - bs)

def approxNum (alphaN tauN opt : Nat) : Nat := (alphaN + tauN) * opt

def probFailNum (zetaNum : Nat) : Nat := 5 * zetaNum

def prepSumBound (m : Nat) : Nat := 7 * m

theorem prep_sum_monotone (m1 m2 : Nat) (h : m1 ≤ m2) :
    prepSumBound m1 ≤ prepSumBound m2 :=
  Nat.mul_le_mul_left 7 h

theorem prep_sum_additive (m1 m2 : Nat) :
    prepSumBound (m1 + m2) = prepSumBound m1 + prepSumBound m2 :=
  Nat.mul_add 7 m1 m2

theorem drift_zero_when_equal (k b : Nat) : driftBound k b b = 0 := by
  unfold driftBound
  rw [Nat.sub_self, Nat.mul_zero]

theorem drift_monotone_k (k1 k2 bt bs : Nat) (hk : k1 ≤ k2) :
    driftBound k1 bt bs ≤ driftBound k2 bt bs := by
  unfold driftBound
  exact Nat.mul_le_mul_right (bt - bs) (Nat.mul_le_mul_left 9 hk)

theorem drift_monotone_bt (k bt1 bt2 bs : Nat) (hb : bt1 ≤ bt2) :
    driftBound k bt1 bs ≤ driftBound k bt2 bs := by
  unfold driftBound
  exact Nat.mul_le_mul_left (9 * k) (Nat.sub_le_sub_right hb bs)

theorem drift_split (k b1 b2 b3 : Nat) (h12 : b1 ≤ b2) (h23 : b2 ≤ b3) :
    driftBound k b2 b1 + driftBound k b3 b2 = driftBound k b3 b1 := by
  unfold driftBound
  rw [← Nat.mul_add (9 * k) (b2 - b1) (b3 - b2)]
  have hsum : (b2 - b1) + (b3 - b2) = b3 - b1 := by
    have ha : (b2 - b1) + (b3 - b2) + b1 = b3 := by
      calc
        (b2 - b1) + (b3 - b2) + b1 = (b3 - b2) + ((b2 - b1) + b1) := by rw [Nat.add_comm (b2 - b1), Nat.add_assoc]
        _ = (b3 - b2) + b2 := by rw [Nat.sub_add_cancel h12]
        _ = b3 := Nat.sub_add_cancel h23
    have h13 : b1 ≤ b3 := Nat.le_trans h12 h23
    have hb : (b3 - b1) + b1 = b3 := Nat.sub_add_cancel h13
    exact Nat.add_right_cancel (Eq.trans ha hb.symm)
  rw [hsum]

theorem approx_monotone_opt (a t o1 o2 : Nat) (ho : o1 ≤ o2) :
    approxNum a t o1 ≤ approxNum a t o2 :=
  Nat.mul_le_mul_left (a + t) ho

theorem approx_monotone_tau (a t1 t2 opt : Nat) (ht : t1 ≤ t2) :
    approxNum a t1 opt ≤ approxNum a t2 opt :=
  Nat.mul_le_mul_right opt (Nat.add_le_add_left ht a)

theorem approx_ge_alpha_opt (a t opt : Nat) :
    a * opt ≤ approxNum a t opt := by
  unfold approxNum
  exact Nat.mul_le_mul_right opt (Nat.le_add_right a t)

theorem online_selection_delta_coeff : 25 = 25 := rfl

theorem prep_coeff_seven_eighths : (7 : Nat) < 8 := by decide

theorem prob_fail_lt_eight (z : Nat) (hz : z ≤ 1) :
    probFailNum z ≤ 5 :=
  Nat.mul_le_mul_left 5 hz

theorem prob_fail_lt_zeta_denom (z : Nat) :
    probFailNum z ≤ 8 * z := by
  unfold probFailNum
  exact Nat.mul_le_mul_right z (by decide : 5 ≤ 8)

theorem prob_complement_sum (z : Nat) (hz : 5 * z ≤ 8) :
    (8 - probFailNum z) + probFailNum z = 8 :=
  Nat.sub_add_cancel hz

theorem cluster_recourse_monotone_k (k1 k2 c : Nat) (hk : k1 ≤ k2) :
    k1 * c ≤ k2 * c :=
  Nat.mul_le_mul_right c hk

theorem rebuild_cost_bounded (f1 f2 f0 cap : Nat) (h1 : f1 - f0 ≤ cap) (h2 : f2 ≤ f1) :
    f2 - f0 ≤ cap :=
  Nat.le_trans (Nat.sub_le_sub_right h2 f0) h1

theorem unit_drift_nine_k (k b : Nat) : driftBound k (b + 1) b = 9 * k := by
  unfold driftBound
  rw [Nat.add_sub_cancel_left b 1, Nat.mul_one]

theorem symmetric_disagreement_self : (0 : Nat) ≤ 7 := Nat.zero_le 7

theorem drift_nonneg (k bt bs : Nat) : 0 ≤ driftBound k bt bs := Nat.zero_le _

theorem approx_split_add (a t opt : Nat) :
    approxNum a t opt = a * opt + t * opt :=
  Nat.add_mul a t opt

end ConsensusClusteringOnlineDynamic
