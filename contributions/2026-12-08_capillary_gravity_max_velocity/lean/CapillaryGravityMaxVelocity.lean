namespace CapillaryGravityMaxVelocity

/-- Scaled critical speed ratio: `lamNum g = 6 * g`, representing `11 * lambda_* = 6 * g`. -/
def lamNum (g : Int) : Int := 6 * g

/-- Scaled Bond / surface tension ratio: `sigmaNum g = g`, representing `11 * sigma = g`. -/
def sigmaNum (g : Int) : Int := g

/-- Exponential power `3^n` giving `exp(2 n d_*)` at `d_* = (1/2) ln 3`. -/
def expPow3 : Nat -> Nat
  | 0 => 1
  | n + 1 => 3 * expPow3 n

/-- Numerator of `cosh^2(n d_*) = (3^n + 1)^2 / (4 * 3^n)`. -/
def coshSqNum (n : Nat) : Nat := (expPow3 n + 1) * (expPow3 n + 1)

/-- Numerator of `sinh^2(n d_*) = (3^n - 1)^2 / (4 * 3^n)`. -/
def sinhSqNum (n : Nat) : Nat := (expPow3 n - 1) * (expPow3 n - 1)

/-- Common denominator of `cosh^2(n d_*)` and `sinh^2(n d_*)`. -/
def hypDen (n : Nat) : Nat := 4 * expPow3 n

/-- Scaled Bernoulli constant `11 * Q_* = 6 g + 22 g d`. -/
def qScaled (g d : Int) : Int := lamNum g + 22 * g * d

/-- Numerator of `r^2 = (8 + 6 d) / (20 + 9 d)`. -/
def rSqNum (d : Int) : Int := 8 + 6 * d

/-- Denominator of `r^2 = (8 + 6 d) / (20 + 9 d)`. -/
def rSqDen (d : Int) : Int := 20 + 9 * d

/-- Numerator of mode-`n` slope `2 n^2 3^n / (3^n - 1)^2`. -/
def cModSlopeNum (n : Nat) : Nat := 2 * n * n * expPow3 n

theorem lambda_over_sigma (g : Int) : lamNum g = 6 * sigmaNum g := rfl

theorem lambda_plus_five_sigma (g : Int) : lamNum g + 5 * sigmaNum g = 11 * g := by
  dsimp [lamNum, sigmaNum]
  have h : 6 * g + 5 * g = (6 + 5) * g := (Int.add_mul 6 5 g).symm
  rw [h]
  rfl

theorem c1_second_order_exact (g b : Int) : 11 * lamNum g * b = 2 * (33 * g * b) := by
  dsimp [lamNum]
  have h1 : 11 * (6 * g) = 66 * g := by
    rw [← Int.mul_assoc 11 6 g]
    rfl
  rw [h1]
  have h2 : (66 : Int) * g = (2 * 33) * g := rfl
  rw [h2, Int.mul_assoc 2 33 g, Int.mul_assoc 2 (33 * g) b]

theorem c2_second_order_exact (g : Int) : 11 * lamNum g = 2 * (33 * g) := by
  dsimp [lamNum]
  have h1 : 11 * (6 * g) = (2 * 33) * g := by
    rw [← Int.mul_assoc 11 6 g]
    rfl
  rw [h1, Int.mul_assoc 2 33 g]

theorem expPow3_pos (n : Nat) : 1 <= expPow3 n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    dsimp [expPow3]
    have h : 1 <= 3 * 1 := by decide
    exact Nat.le_trans h (Nat.mul_le_mul_left 3 ih)

theorem hyp_pythagorean_exact (n : Nat) : coshSqNum n = sinhSqNum n + hypDen n := by
  dsimp [coshSqNum, sinhSqNum, hypDen]
  have h1 : 1 <= expPow3 n := expPow3_pos n
  have hdiff : (expPow3 n - 1) + 1 = expPow3 n := Nat.sub_add_cancel h1
  have hadd : expPow3 n + 1 = (expPow3 n - 1) + 2 := by
    rw [← hdiff]
    exact Nat.add_assoc (expPow3 n - 1) 1 1
  rw [hadd]
  have hexp : ((expPow3 n - 1) + 2) * ((expPow3 n - 1) + 2) =
      (expPow3 n - 1) * (expPow3 n - 1) + 4 * (expPow3 n - 1) + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h2a : (expPow3 n - 1) * 2 = 2 * (expPow3 n - 1) := Nat.mul_comm _ 2
    rw [h2a]
    have h2b : 2 * (expPow3 n - 1) + (2 * (expPow3 n - 1) + 2 * 2) =
        (2 + 2) * (expPow3 n - 1) + 4 := by
      rw [← Nat.add_assoc, Nat.add_mul 2 2 (expPow3 n - 1)]
    rw [Nat.add_assoc ((expPow3 n - 1) * (expPow3 n - 1)), h2b, Nat.add_assoc]
  rw [hexp]
  have h4 : 4 * (expPow3 n - 1) + 4 = 4 * expPow3 n := by
    have hs : 4 * (expPow3 n - 1) + 4 * 1 = 4 * ((expPow3 n - 1) + 1) :=
      (Nat.mul_add 4 (expPow3 n - 1) 1).symm
    rw [Nat.mul_one 4] at hs
    rw [hs, hdiff]
  rw [Nat.add_assoc ((expPow3 n - 1) * (expPow3 n - 1)), h4]

theorem sinhSq_mode1_exact : sinhSqNum 1 = 4 /\ hypDen 1 = 12 := by
  decide

theorem coth_mode1_exact : (expPow3 1 + 1) = 2 * (expPow3 1 - 1) := by
  decide

theorem sinhSq_mode2_exact : sinhSqNum 2 = 64 /\ hypDen 2 = 36 := by
  decide

theorem mu_mode2_exact : 2 * (expPow3 2 + 1) * 2 = 5 * (expPow3 2 - 1) := by
  decide

theorem bernoulli_constant_scaled (g d : Int) : qScaled g d = 6 * g + 22 * g * d := rfl

theorem bernoulli_constant_factor (g d : Int) : qScaled g d = 2 * (3 * g + 11 * g * d) := by
  rw [bernoulli_constant_scaled]
  rw [Int.mul_add 2 (3 * g) (11 * g * d)]
  have h1 : 2 * (3 * g) = (2 * 3) * g := (Int.mul_assoc 2 3 g).symm
  have h2 : 2 * (11 * g * d) = (2 * 11) * g * d := by
    rw [← Int.mul_assoc 2 (11 * g) d, ← Int.mul_assoc 2 11 g]
  rw [h1, h2]
  rfl

theorem rSqNum_pos {d : Int} (hd : 0 <= d) : 0 < rSqNum d := by
  dsimp [rSqNum]
  have h6 : 0 <= 6 * d := Int.mul_nonneg (by decide) hd
  have h8 : 0 < (8 : Int) := by decide
  exact Int.add_pos_of_pos_of_nonneg h8 h6

theorem rSqDen_gt_num {d : Int} (hd : 0 <= d) : rSqNum d < rSqDen d := by
  dsimp [rSqNum, rSqDen]
  have hdiff : (20 + 9 * d) - (8 + 6 * d) = 12 + 3 * d := by
    rw [Int.sub_eq_add_neg (a := 20 + 9 * d) (b := 8 + 6 * d)]
    rw [Int.neg_add (a := 8) (b := 6 * d)]
    rw [← Int.add_assoc (20 + 9 * d) (-8) (-(6 * d))]
    rw [Int.add_assoc 20 (9 * d) (-8), Int.add_comm (9 * d) (-8), ← Int.add_assoc 20 (-8) (9 * d)]
    have h20 : (20 : Int) + -8 = 12 := by decide
    rw [h20, Int.add_assoc 12 (9 * d) (-(6 * d)), ← Int.sub_eq_add_neg (a := 9 * d) (b := 6 * d)]
    have h96 : 9 * d - 6 * d = (9 - 6) * d := (Int.sub_mul 9 6 d).symm
    rw [h96]
    rfl
  have hpos : 0 < 12 + 3 * d :=
    Int.add_pos_of_pos_of_nonneg (by decide) (Int.mul_nonneg (by decide) hd)
  rw [← hdiff] at hpos
  exact Int.sub_pos.mp hpos

theorem rSq_lower_bound {d : Int} (hd : 0 < d) : 2 * rSqDen d < 5 * rSqNum d := by
  dsimp [rSqNum, rSqDen]
  rw [Int.mul_add 2 20 (9 * d), Int.mul_add 5 8 (6 * d)]
  have hl : 2 * (9 * d) = 18 * d := (Int.mul_assoc 2 9 d).symm
  have hr : 5 * (6 * d) = 30 * d := (Int.mul_assoc 5 6 d).symm
  rw [hl, hr]
  have h40 : (2 : Int) * 20 = 40 := by decide
  have h40r : (5 : Int) * 8 = 40 := by decide
  rw [h40, h40r]
  have hm : 18 * d < 30 * d := Int.mul_lt_mul_of_pos_right (by decide : (18 : Int) < 30) hd
  exact Int.add_lt_add_left hm 40

theorem rSq_upper_bound {d : Int} (_hd : 0 <= d) : 3 * rSqNum d < 2 * rSqDen d := by
  dsimp [rSqNum, rSqDen]
  rw [Int.mul_add 3 8 (6 * d), Int.mul_add 2 20 (9 * d)]
  have hl : 3 * (6 * d) = 18 * d := (Int.mul_assoc 3 6 d).symm
  have hr : 2 * (9 * d) = 18 * d := (Int.mul_assoc 2 9 d).symm
  rw [hl, hr]
  have hlt : (24 : Int) < 40 := by decide
  exact Int.add_lt_add_right hlt (18 * d)

theorem rSq_cross_mono {d1 d2 : Int} (h : d1 < d2) :
    rSqNum d1 * rSqDen d2 < rSqNum d2 * rSqDen d1 := by
  dsimp [rSqNum, rSqDen]
  have hdiff : (8 + 6 * d2) * (20 + 9 * d1) - (8 + 6 * d1) * (20 + 9 * d2) = 48 * (d2 - d1) := by
    rw [Int.add_mul 8 (6 * d2) (20 + 9 * d1), Int.mul_add 8 20 (9 * d1),
        Int.mul_add (6 * d2) 20 (9 * d1)]
    rw [Int.add_mul 8 (6 * d1) (20 + 9 * d2), Int.mul_add 8 20 (9 * d2),
        Int.mul_add (6 * d1) 20 (9 * d2)]
    have ha1 : 6 * d2 * 20 = 120 * d2 := by
      rw [Int.mul_comm (6 * d2) 20, ← Int.mul_assoc 20 6 d2]
      rfl
    have ha2 : 6 * d1 * 20 = 120 * d1 := by
      rw [Int.mul_comm (6 * d1) 20, ← Int.mul_assoc 20 6 d1]
      rfl
    have hb1 : 8 * (9 * d1) = 72 * d1 := (Int.mul_assoc 8 9 d1).symm
    have hb2 : 8 * (9 * d2) = 72 * d2 := (Int.mul_assoc 8 9 d2).symm
    have hc1 : 6 * d2 * (9 * d1) = 54 * (d1 * d2) := by
      rw [Int.mul_assoc 6 d2 (9 * d1)]
      have hm : d2 * (9 * d1) = 9 * (d1 * d2) := by
        rw [← Int.mul_assoc d2 9 d1, Int.mul_comm d2 9, Int.mul_assoc 9 d2 d1, Int.mul_comm d2 d1]
      rw [hm, ← Int.mul_assoc 6 9 (d1 * d2)]
      rfl
    have hc2 : 6 * d1 * (9 * d2) = 54 * (d1 * d2) := by
      rw [Int.mul_assoc 6 d1 (9 * d2)]
      have hm : d1 * (9 * d2) = 9 * (d1 * d2) := by
        rw [← Int.mul_assoc d1 9 d2, Int.mul_comm d1 9, Int.mul_assoc 9 d1 d2]
      rw [hm, ← Int.mul_assoc 6 9 (d1 * d2)]
      rfl
    have cancelLeft : forall (a b c : Int), (a + b) + (-a + c) = b + c := by
      intro a b c
      rw [Int.add_assoc a b (-a + c)]
      rw [← Int.add_assoc b (-a) c, Int.add_comm b (-a), Int.add_assoc (-a) b c]
      rw [← Int.add_assoc a (-a) (b + c), Int.add_right_neg, Int.zero_add]
    rw [ha1, ha2, hb1, hb2, hc1, hc2]
    rw [Int.sub_eq_add_neg (a := 8 * 20 + 72 * d1 + (120 * d2 + 54 * (d1 * d2)))
          (b := 8 * 20 + 72 * d2 + (120 * d1 + 54 * (d1 * d2)))]
    rw [Int.neg_add (a := 8 * 20 + 72 * d2) (b := 120 * d1 + 54 * (d1 * d2))]
    rw [Int.neg_add (a := 8 * 20) (b := 72 * d2)]
    rw [Int.neg_add (a := 120 * d1) (b := 54 * (d1 * d2))]
    rw [← Int.add_assoc (8 * 20 + 72 * d1) (120 * d2) (54 * (d1 * d2))]
    rw [Int.add_comm (8 * 20 + 72 * d1 + 120 * d2) (54 * (d1 * d2))]
    rw [Int.add_comm (-(8 * 20) + -(72 * d2)) (-(120 * d1) + -(54 * (d1 * d2)))]
    rw [Int.add_comm (-(120 * d1)) (-(54 * (d1 * d2)))]
    rw [Int.add_assoc (-(54 * (d1 * d2))) (-(120 * d1)) (-(8 * 20) + -(72 * d2))]
    rw [cancelLeft (54 * (d1 * d2)) (8 * 20 + 72 * d1 + 120 * d2) (-(120 * d1) + (-(8 * 20) + -(72 * d2)))]
    rw [Int.add_assoc (8 * 20) (72 * d1) (120 * d2)]
    rw [Int.add_comm (-(120 * d1)) (-(8 * 20) + -(72 * d2))]
    rw [Int.add_assoc (-(8 * 20)) (-(72 * d2)) (-(120 * d1))]
    rw [cancelLeft (8 * 20) (72 * d1 + 120 * d2) (-(72 * d2) + -(120 * d1))]
    rw [Int.add_comm (72 * d1) (120 * d2), Int.add_comm (-(72 * d2)) (-(120 * d1))]
    rw [Int.add_assoc (120 * d2) (72 * d1) (-(120 * d1) + -(72 * d2))]
    rw [Int.add_comm (72 * d1) (-(120 * d1) + -(72 * d2))]
    rw [Int.add_assoc (-(120 * d1)) (-(72 * d2)) (72 * d1)]
    rw [Int.add_comm (-(120 * d1)) (-(72 * d2) + 72 * d1)]
    rw [← Int.add_assoc (120 * d2) (-(72 * d2) + 72 * d1) (-(120 * d1))]
    rw [← Int.add_assoc (120 * d2) (-(72 * d2)) (72 * d1)]
    have h120 : 120 * d2 + -(72 * d2) = 48 * d2 := by
      rw [← Int.sub_eq_add_neg (a := 120 * d2) (b := 72 * d2), ← Int.sub_mul 120 72 d2]
      rfl
    rw [h120, Int.add_assoc (48 * d2) (72 * d1) (-(120 * d1))]
    have h72 : 72 * d1 + -(120 * d1) = -(48 * d1) := by
      have hm : (72 : Int) * d1 + -(120 * d1) = 72 * d1 + (-120) * d1 := by
        rw [Int.neg_mul 120 d1]
      rw [hm, ← Int.add_mul 72 (-120) d1]
      have hc3 : (72 : Int) + -120 = -48 := by decide
      rw [hc3, Int.neg_mul 48 d1]
    rw [h72, ← Int.sub_eq_add_neg (a := 48 * d2) (b := 48 * d1)]
    exact (Int.mul_sub 48 d2 d1).symm
  have hpos : 0 < 48 * (d2 - d1) := Int.mul_pos (by decide) (Int.sub_pos.mpr h)
  rw [← hdiff] at hpos
  exact Int.sub_pos.mp hpos

theorem cModSlope_mode1_exact : cModSlopeNum 1 = 6 /\ (expPow3 1 - 1) * (expPow3 1 - 1) = 4 := by
  decide

theorem sinhSq_lt_coshSq (n : Nat) : sinhSqNum n < coshSqNum n := by
  rw [hyp_pythagorean_exact]
  have hden : 0 < hypDen n := by
    dsimp [hypDen]
    have h1 : 1 <= expPow3 n := expPow3_pos n
    have h4 : 0 < 4 * expPow3 n := Nat.mul_pos (by decide) h1
    exact h4
  have hlt : sinhSqNum n + 0 < sinhSqNum n + hypDen n := Nat.add_lt_add_left hden (sinhSqNum n)
  rw [Nat.add_zero] at hlt
  exact hlt

theorem lam1Sq_factor (g : Int) : lamNum g * lamNum g = 36 * (g * g) := by
  dsimp [lamNum]
  rw [Int.mul_assoc 6 g (6 * g)]
  have hm : g * (6 * g) = 6 * (g * g) := by
    rw [← Int.mul_assoc g 6 g, Int.mul_comm g 6, Int.mul_assoc 6 g g]
  rw [hm, ← Int.mul_assoc 6 6 (g * g)]
  rfl

end CapillaryGravityMaxVelocity
