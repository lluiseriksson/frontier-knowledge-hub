namespace NonclairvoyantLossyPreemption

def scaledTwoMinusGamma (num den : Nat) : Nat := 2 * den - num

def scaledOneMinusGamma (num den : Nat) : Nat := den - num

def k1AlphaScaled (num den : Nat) : Nat := 3 * den - num

def alphaKillRestart (k : Nat) : Nat := 2 ^ (k + 1) - 1

def alphaLossless (k : Nat) : Nat := k + 1

def roundRobinPowerK (k : Nat) : Nat := k + 1

def bOptTimesDenSq (den q : Nat) : Nat := (den + q) * (q * q + den * q)

theorem diff_squares (x y : Nat) (h : x <= y) :
    (y - x) * (y + x) = y * y - x * x := by
  have hmain : (y - x) * (y + x) + x * x = y * y := by
    rw [Nat.mul_add (y - x) y x, Nat.add_assoc ((y - x) * y) ((y - x) * x) (x * x)]
    rw [← Nat.add_mul (y - x) x x, Nat.sub_add_cancel h, Nat.mul_comm y x]
    rw [← Nat.add_mul (y - x) x y, Nat.sub_add_cancel h]
  rw [← hmain, Nat.add_sub_cancel]

theorem k1_alpha_gamma_zero (den : Nat) :
    k1AlphaScaled 0 den = 3 * den := by
  unfold k1AlphaScaled
  exact Nat.sub_zero (3 * den)

theorem k1_alpha_gamma_one (den : Nat) :
    k1AlphaScaled den den = 2 * den := by
  unfold k1AlphaScaled
  have h1 : 3 * den = 2 * den + den := by
    change (2 + 1) * den = 2 * den + den
    rw [Nat.add_mul 2 1 den, Nat.one_mul den]
  rw [h1, Nat.add_sub_cancel]

theorem k1_closed_form_matches_poly (num den : Nat) (hle : num <= den) :
    scaledOneMinusGamma num den * k1AlphaScaled num den =
      scaledTwoMinusGamma num den * scaledTwoMinusGamma num den - den * den := by
  unfold scaledOneMinusGamma k1AlphaScaled scaledTwoMinusGamma
  have h2 : 2 * den = den + den := Nat.two_mul den
  have h3 : 3 * den = den + 2 * den := by
    change (2 + 1) * den = den + 2 * den
    rw [Nat.add_mul 2 1 den, Nat.one_mul den, Nat.add_comm (2 * den) den]
  have ha : den <= 2 * den - num := by
    rw [h2, Nat.add_sub_assoc hle den]
    exact Nat.le_add_right den (den - num)
  have hlhs1 : 2 * den - num - den = den - num := by
    rw [h2, Nat.add_sub_assoc hle den, Nat.add_comm den (den - num), Nat.add_sub_cancel]
  have hlhs2 : 2 * den - num + den = 3 * den - num := by
    rw [Nat.add_comm (2 * den - num) den]
    have hnum2 : num <= 2 * den := Nat.le_trans hle (Nat.le_add_left den den |> fun h => by rw [h2]; exact h)
    rw [← Nat.add_sub_assoc hnum2 den, ← h3]
  rw [← hlhs1, ← hlhs2]
  exact diff_squares den (2 * den - num) ha

theorem kill_restart_k1 : alphaKillRestart 1 = 3 := rfl

theorem kill_restart_k2 : alphaKillRestart 2 = 7 := rfl

theorem kill_restart_k3 : alphaKillRestart 3 = 15 := rfl

theorem lossless_k1 : alphaLossless 1 = 2 := rfl

theorem round_robin_matches_lossless (k : Nat) :
    roundRobinPowerK k = alphaLossless k := rfl

theorem kill_restart_ge_lossless_k1 :
    alphaLossless 1 <= alphaKillRestart 1 := by
  exact Nat.le_add_right 2 1

theorem kill_restart_pos (k : Nat) : 1 <= alphaKillRestart k := by
  unfold alphaKillRestart
  have hpow : 2 <= 2 ^ (k + 1) := by
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2]
    exact Nat.le_mul_of_pos_right 2 (Nat.pow_pos (Nat.succ_pos 1))
  exact Nat.le_sub_of_add_le hpow

theorem scaled_two_minus_gamma_monotone (n1 n2 den : Nat) (h : n1 <= n2) :
    scaledTwoMinusGamma n2 den <= scaledTwoMinusGamma n1 den := by
  unfold scaledTwoMinusGamma
  exact Nat.sub_le_sub_left h (2 * den)

theorem scaled_two_minus_gamma_ge_den (num den : Nat) (h : num <= den) :
    den <= scaledTwoMinusGamma num den := by
  unfold scaledTwoMinusGamma
  rw [Nat.two_mul, Nat.add_sub_assoc h den]
  exact Nat.le_add_right den (den - num)

theorem b_opt_algebra (den q : Nat) :
    (den + q) * (q * q + den * q) = q * ((den + q) * (den + q)) := by
  have h1 : q * q + den * q = q * (q + den) := by
    rw [Nat.mul_comm den q, ← Nat.mul_add q q den]
  rw [h1, Nat.add_comm q den, ← Nat.mul_assoc (den + q) q (den + q)]
  rw [Nat.mul_comm (den + q) q, Nat.mul_assoc q (den + q) (den + q)]

theorem alpha_two_gamma_half_scaled : (3 * 3 * 3 - 8) = 19 := rfl

theorem b_scaling_q_half_match : 3 * (1 + 2 * 2) = 15 := rfl

theorem preemption_loss_zero_at_gamma_one (y : Nat) :
    (1 - 1) * y = 0 := by
  rw [Nat.sub_self, Nat.zero_mul]

theorem preemption_loss_full_at_gamma_zero (y : Nat) :
    (1 - 0) * y = y := by
  rw [Nat.sub_zero, Nat.one_mul]

theorem spt_three_unit_jobs_sum : 1 + 2 + 3 = 6 := rfl

theorem kill_restart_three_unit_jobs_alg : (3 + 1) + (3 + 2) + (3 + 3) = 15 := rfl

end NonclairvoyantLossyPreemption
