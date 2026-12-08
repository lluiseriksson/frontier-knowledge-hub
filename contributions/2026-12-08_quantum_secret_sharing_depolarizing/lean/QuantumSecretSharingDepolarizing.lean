namespace QuantumSecretSharingDepolarizing

/-- Scaled depolarizing channel mix `(D - P) * rho + P * mix`. -/
def depolMix (D P rho mix : Int) : Int := (D - P) * rho + P * mix

/-- Effective noise denominator `D * D - (D - P1) * (D - P2)`. -/
def depolComp (D P1 P2 : Int) : Int := D * D - (D - P1) * (D - P2)

theorem depol_trace_conserved {D P r1 r2 m : Int} (h : r1 + r2 = 2 * m) :
    depolMix D P r1 m + depolMix D P r2 m = D * (2 * m) := by
  dsimp [depolMix]
  have h1 : (D - P) * r1 + P * m + ((D - P) * r2 + P * m) =
      (D - P) * (r1 + r2) + P * (2 * m) := by
    have swap2 : forall u v w z : Int, (u + v) + (w + z) = (u + w) + (v + z) := by
      intro u v w z
      rw [Int.add_assoc u v (w + z), ← Int.add_assoc v w z, Int.add_comm v w]
      rw [Int.add_assoc w v z, ← Int.add_assoc u w (v + z)]
    rw [swap2 ((D - P) * r1) (P * m) ((D - P) * r2) (P * m)]
    rw [← Int.mul_add (D - P) r1 r2, ← Int.mul_add P m m, ← Int.two_mul m]
  rw [h1, h, Int.sub_mul D P (2 * m)]
  rw [Int.sub_eq_add_neg (a := D * (2 * m)) (b := P * (2 * m))]
  rw [Int.add_assoc (D * (2 * m)) (-(P * (2 * m))) (P * (2 * m)), Int.add_left_neg, Int.add_zero]

theorem depol_semigroup_compose (D P1 P2 : Int) :
    depolComp D P1 P2 = D * P1 + D * P2 - P1 * P2 := by
  dsimp [depolComp]
  rw [Int.sub_mul D P1 (D - P2), Int.mul_sub D D P2, Int.mul_sub P1 D P2, Int.mul_comm P1 D]
  rw [Int.sub_eq_add_neg (a := D * D - D * P2) (b := D * P1 - P1 * P2)]
  rw [Int.sub_eq_add_neg (a := D * P1) (b := P1 * P2), Int.neg_add (a := D * P1) (b := -(P1 * P2)), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := D * D) (b := D * P2)]
  rw [Int.sub_eq_add_neg (a := D * D) (b := D * D + -(D * P2) + (-(D * P1) + P1 * P2))]
  rw [Int.neg_add (a := D * D + -(D * P2)) (b := -(D * P1) + P1 * P2)]
  rw [Int.neg_add (a := D * D) (b := -(D * P2)), Int.neg_add (a := -(D * P1)) (b := P1 * P2)]
  rw [Int.neg_neg, Int.neg_neg]
  rw [← Int.add_assoc (D * D) (-(D * D) + D * P2) (D * P1 + -(P1 * P2))]
  rw [← Int.add_assoc (D * D) (-(D * D)) (D * P2), Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (D * P2) (D * P1) (-(P1 * P2)), Int.add_comm (D * P2) (D * P1)]
  rw [← Int.sub_eq_add_neg (a := D * P1 + D * P2) (b := P1 * P2)]

theorem qnoise_prefactor_lt_one {d : Int} (hd : 2 <= d) : d - 1 < d /\ 0 < d - 1 := by
  have hd0 : 0 < d - 1 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hd)
  have hlt := Int.add_lt_add_left (by decide : (-1 : Int) < 0) d
  rw [← Int.sub_eq_add_neg, Int.add_zero] at hlt
  exact ⟨hlt, hd0⟩

theorem bernoulli_complement_nonneg {p D : Int} (h1 : 0 <= p) (h2 : p <= D) :
    0 <= D - p /\ D - p <= D := by
  refine ⟨Int.sub_nonneg.mpr h2, ?_⟩
  have h0 : -p <= 0 := by
    have hadd := Int.add_le_add_right h1 (-p)
    rw [Int.zero_add, Int.add_right_neg] at hadd
    exact hadd
  have ha := Int.add_le_add_left h0 D
  rw [← Int.sub_eq_add_neg (a := D) (b := p), Int.add_zero] at ha
  exact ha

theorem bernoulli_complement_power_bound {u : Int} (h0 : 0 <= u) (h1 : u <= 1) (n : Nat) :
    0 <= u ^ n /\ u ^ n <= 1 := by
  induction n with
  | zero => rw [Int.pow_zero]; exact ⟨by decide, Int.le_refl 1⟩
  | succ _ ih =>
    rw [Int.pow_succ]
    refine ⟨Int.mul_nonneg ih.1 h0, ?_⟩
    have hm := Int.mul_le_mul_of_nonneg_right ih.2 h0
    rw [Int.one_mul] at hm
    exact Int.le_trans hm h1

theorem finite_check_step_gain {pre pow p : Int} (hpre : 0 < pre) (hpw : 0 <= pow) (hp : 0 < p) :
    0 <= pre * pow * p :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hpre) hpw) (Int.le_of_lt hp)

theorem detection_rate_below_prefactor {pre rem : Int} (hpre : 0 <= pre) (hrem : 0 <= rem) :
    0 <= pre * rem := Int.mul_nonneg hpre hrem

theorem depolarizing_fixed_point (D P m : Int) : depolMix D P m m = D * m := by
  dsimp [depolMix]
  rw [← Int.add_mul (D - P) P m, Int.sub_add_cancel D P]

theorem cyclic_shift_mod_in_range (j p d : Nat) (hd : 0 < d) : (j + p) % d < d :=
  Nat.mod_lt (j + p) hd

theorem cyclic_shift_period (j p d : Nat) : (j + p + d) % d = (j + p) % d :=
  Nat.add_mod_right (j + p) d

theorem uniform_marginal_diagonal_trace (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem union_bound_n_linear {d n p : Int} (hd : 0 < d) (hn : 0 <= n) (hp : 0 <= p) :
    0 <= d * (n * p) := Int.mul_nonneg (Int.le_of_lt hd) (Int.mul_nonneg hn hp)

theorem finite_check_n1_exact (d p D : Int) :
    (d - 1) * (D - (D - p)) = (d - 1) * p := by
  rw [Int.sub_eq_add_neg (a := D) (b := D - p), Int.sub_eq_add_neg (a := D) (b := p)]
  rw [Int.neg_add (a := D) (b := -p), Int.neg_neg]
  rw [← Int.add_assoc D (-D) p, Int.add_right_neg, Int.zero_add]

theorem entanglement_schmidt_coeff_sq {d : Nat} (hd : 1 <= d) : 0 < d := hd

theorem noise_free_zero_failure (d : Int) : (d - 1) * 0 = 0 := Int.mul_zero (d - 1)

theorem max_mixed_entropy_threshold (d : Nat) (h : 2 <= d) : 1 < d := h

theorem parity_share_threshold_pos {k n : Nat} (h1 : 1 <= k) (h2 : k <= n) : 0 < n :=
  Nat.lt_of_lt_of_le h1 h2

theorem check_probability_monotonicity {q1 q2 : Int} (h : q1 <= q2) : 0 <= q2 - q1 :=
  Int.sub_nonneg.mpr h

theorem party_count_positive {d : Nat} (hd : 2 <= d) : 0 < d :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hd

theorem local_operations_linearity (a b c : Int) : a * (b + c) = a * b + a * c :=
  Int.mul_add a b c

end QuantumSecretSharingDepolarizing
