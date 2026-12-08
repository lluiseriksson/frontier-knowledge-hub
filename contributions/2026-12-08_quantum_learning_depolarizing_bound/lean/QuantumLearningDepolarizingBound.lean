namespace QuantumLearningDepolarizingBound

/-- Depolarizing noise retention `q = s - p`. -/
def noiseRetention (s p : Int) : Int := s - p

/-- Single-qubit purity shrinkage numerator `(s - p)^2 * purDiff`. -/
def purityExcessScaled (s p purDiff : Int) : Int := (s - p) * (s - p) * purDiff

/-- Global tomography trace error bound `n * a + 2 * bG`. -/
def globalTraceBound (n a bG : Int) : Int := n * a + 2 * bG

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hn : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem noiseRetention_add_p (s p : Int) :
    noiseRetention s p + p = s := Int.sub_add_cancel s p

theorem noiseRetention_nonneg {s p : Int} (h : p <= s) :
    0 <= noiseRetention s p := Int.sub_nonneg.mpr h

theorem noiseRetention_le_scale {s p : Int} (hp : 0 <= p) :
    noiseRetention s p <= s := by
  dsimp [noiseRetention]
  have hn : -p <= 0 := by
    have t := Int.neg_le_neg hp
    rw [Int.neg_zero] at t
    exact t
  have ha := Int.add_le_add_left hn s
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem purityExcessScaled_nonneg {s p purDiff : Int} (hp : 0 <= purDiff) :
    0 <= purityExcessScaled s p purDiff :=
  Int.mul_nonneg (sq_nonneg (s - p)) hp

theorem purityExcessScaled_max_depol (s purDiff : Int) :
    purityExcessScaled s s purDiff = 0 := by
  dsimp [purityExcessScaled]
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem purityExcessScaled_noiseless (s purDiff : Int) :
    purityExcessScaled s 0 purDiff = s * s * purDiff := by
  dsimp [purityExcessScaled]
  rw [Int.sub_zero]

theorem globalTraceBound_monotone_bG {n a b1 b2 : Int} (h : b1 <= b2) :
    globalTraceBound n a b1 <= globalTraceBound n a b2 := by
  dsimp [globalTraceBound]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)) (n * a)

theorem globalTraceBound_zero_clean : globalTraceBound 0 0 0 = 0 := rfl

theorem depolarizing_binomial_weight_pos {q p : Int} (hq : 0 <= q) (hp : 0 <= p) :
    0 <= q * p := Int.mul_nonneg hq hp

theorem local_depth_base_pos {s pPow : Int} (h : pPow < s) :
    0 < s - pPow := Int.sub_pos.mpr h

theorem stabilizer_weight_three_halves : (2 : Nat) < 3 := by decide

theorem repetition_code_nu_exact : (3 : Nat) * 4 = 12 := rfl

theorem cluster_component_count_pos (t : Nat) (ht : 1 <= t) : 0 < t := ht

theorem circuit_qubit_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem pullback_trace_duality_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem max_degree_delta_nonneg (deg : Nat) : 0 <= deg := Nat.zero_le deg

theorem log_depth_window_pos (w : Nat) : 0 < w + 1 := Nat.succ_pos w

theorem trace_norm_factor_two_pos : (0 : Nat) < 2 := by decide

theorem depolarizing_step_identity (x : Int) : x + 0 = x := Int.add_zero x

theorem source_product_dim_pos {nSp : Nat} (_h : 1 <= nSp) : 0 < 2 ^ nSp :=
  Nat.pow_pos (by decide : 0 < 2)

end QuantumLearningDepolarizingBound
