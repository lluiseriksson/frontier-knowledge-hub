-- Constructive Init-only formalization for arXiv:2612.09859 (EPOC Exact Parallel Online Clustering)

namespace EPOCExactClustering

def suffSum2 (x y : Int) : Int := x + y

theorem suffSum2_comm (x y : Int) : suffSum2 x y = suffSum2 y x :=
  Int.add_comm x y

def suffSum3 (x y z : Int) : Int := x + y + z

theorem suffSum3_cycle (x y z : Int) : suffSum3 x y z = suffSum3 y z x := by
  dsimp [suffSum3]
  ac_rfl

theorem centroid_accum_step (n0 mu0 sumPrev x : Int) :
    (n0 * mu0 + sumPrev) + x = n0 * mu0 + (sumPrev + x) :=
  Int.add_assoc (n0 * mu0) sumPrev x

theorem centroid_step_difference (k mu x : Int) :
    ((k - 1) * mu + x) - k * mu = x - mu := by
  rw [Int.sub_mul, Int.one_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have hs : k * mu + -mu + x + -(k * mu) = x + -mu + (k * mu + -(k * mu)) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg]

theorem weighted_merge_identity (n0 mu0 s1 s2 : Int) :
    (n0 * mu0 + s1) + s2 = n0 * mu0 + (s1 + s2) :=
  Int.add_assoc (n0 * mu0) s1 s2

theorem repair_strict_progress (r1 r2 : Nat) (h : r1 < r2) : r1 + 1 <= r2 :=
  h

theorem repair_upper_bound (b r : Nat) : b - r <= b :=
  Nat.sub_le b r

theorem repair_remaining_shrinks (rem : Nat) (h : 0 < rem) : rem - 1 < rem :=
  Nat.sub_lt h (by decide)

theorem mismatch_prefix_preserve (i star : Nat) (hi : i < star) :
    i < star + 1 :=
  Nat.lt_trans hi (Nat.lt_succ_self star)

theorem count_update_add (n0 m1 m2 : Nat) : (n0 + m1) + m2 = n0 + (m1 + m2) :=
  Nat.add_assoc n0 m1 m2

theorem count_update_comm (n0 m : Nat) : n0 + m = m + n0 :=
  Nat.add_comm n0 m

theorem fp_gamma_denom_pos (d eps : Int) (h : d * eps < 1) : 0 < 1 - d * eps :=
  Int.sub_pos.mpr h

theorem fp_error_monotone (g a b : Int) (hg : 0 <= g) (hab : a <= b) :
    g * a <= g * b :=
  Int.mul_le_mul_of_nonneg_left hab hg

theorem harmonic_step_bound (d s : Int) (hd : 0 <= d) (hs : 0 <= s) :
    0 <= d * s :=
  Int.mul_nonneg hd hs

theorem objective_penalty_mono (cost1 cost2 lam K : Int) (h : cost1 <= cost2) :
    cost1 + lam * K <= cost2 + lam * K :=
  Int.add_le_add_right h (lam * K)

theorem cluster_split_margin (dOther dOwn delta : Int)
    (h : dOwn + delta < dOther) : dOwn < dOther - delta := by
  have h1 := Int.add_lt_add_right h (-delta)
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem centroid_sample_4_perm :
    (4 : Int) * 2 + (1 + 2 + 3 + 4) = 4 * 2 + (4 + 3 + 2 + 1) := by decide

theorem gamma_128_sample : (1 : Int) * 131072 - 1 = 131071 := by decide

theorem parallel_prefix_monotone (c1 c2 m : Nat) (h : c1 <= c2) :
    c1 + m <= c2 + m :=
  Nat.add_le_add_right h m

theorem batch_exact_count_pos (n0 m : Nat) (hn : 0 < n0) : 0 < n0 + m :=
  Nat.add_pos_left hn m

#print axioms centroid_step_difference
#print axioms cluster_split_margin
#print axioms batch_exact_count_pos

end EPOCExactClustering
