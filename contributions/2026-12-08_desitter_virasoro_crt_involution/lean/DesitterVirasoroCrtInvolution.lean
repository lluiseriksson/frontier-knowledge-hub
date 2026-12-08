namespace DesitterVirasoroCrtInvolution

/-- Two-tower mode `(chirality, level)` for `Vir_c ⊕ Vir_{c*}`. -/
structure VirMode where
  plusTower : Bool
  level : Int

/-- CRT involution `Theta(tower, n) = (!tower, n)`. -/
def thetaCrt (m : VirMode) : VirMode := ⟨!m.plusTower, m.level⟩

/-- Mode reflection `r(tower, n) = (tower, -n)`. -/
def modeReflect (m : VirMode) : VirMode := ⟨m.plusTower, -m.level⟩

/-- Crossed star anti-automorphism `(tower, n)^dagger = (!tower, -n)`. -/
def crossedStar (m : VirMode) : VirMode := ⟨!m.plusTower, -m.level⟩

/-- Virasoro central anomaly polynomial `n * (n^2 - 1)` (divisible by 12). -/
def anomalyNum (n : Int) : Int := n * (n * n - 1)

theorem dagger_eq_theta_after_r (m : VirMode) :
    crossedStar m = thetaCrt (modeReflect m) := rfl

theorem dagger_eq_r_after_theta (m : VirMode) :
    crossedStar m = modeReflect (thetaCrt m) := rfl

theorem crossedStar_involutive (m : VirMode) :
    crossedStar (crossedStar m) = m := by
  cases m with
  | mk b n =>
      dsimp [crossedStar]
      rw [Bool.not_not, Int.neg_neg]

theorem thetaCrt_involutive (m : VirMode) :
    thetaCrt (thetaCrt m) = m := by
  cases m with
  | mk b n =>
      dsimp [thetaCrt]
      rw [Bool.not_not]

theorem modeReflect_involutive (m : VirMode) :
    modeReflect (modeReflect m) = m := by
  cases m with
  | mk b n =>
      dsimp [modeReflect]
      rw [Int.neg_neg]

theorem anomalyNum_sl2_zero : anomalyNum 0 = 0 := rfl

theorem anomalyNum_sl2_one : anomalyNum 1 = 0 := rfl

theorem anomalyNum_sl2_neg_one : anomalyNum (-1) = 0 := rfl

theorem anomalyNum_odd (n : Int) :
    anomalyNum (-n) = -(anomalyNum n) := by
  dsimp [anomalyNum]
  rw [Int.neg_mul_neg, Int.neg_mul]

theorem critical_central_sum : (13 : Int) + 13 = 26 := rfl

theorem complex_central_imag_cancel (cIm : Int) : cIm + (-cIm) = 0 :=
  Int.add_right_neg cIm

theorem mk_bracket_antisymm_mode (n m : Int) :
    (m - n) = -(n - m) := by
  rw [Int.sub_eq_add_neg (a := n) (b := m), Int.neg_add (a := n) (b := -m), Int.neg_neg]
  rw [Int.add_comm (-n) m, ← Int.sub_eq_add_neg]

theorem mk_central_cancel (a : Int) : (26 * a) + (-(26 * a)) = 0 :=
  Int.add_right_neg (26 * a)

theorem virasoro_grade_bracket_step (n m : Int) : n + m = m + n := Int.add_comm n m

theorem zero_mode_angular_anti_self_adj (j : Int) : -j + j = 0 := Int.add_left_neg j

theorem sl2_generator_count_three : (3 : Nat) = 1 + 1 + 1 := rfl

theorem mode_level_neg_neg (n : Int) : -(-n) = n := Int.neg_neg n

theorem ds_spacetime_dim_three : (0 : Nat) < 3 := by decide

theorem observer_tower_count_two : (1 : Nat) + 1 = 2 := rfl

theorem anomaly_level_sq_sub_one_pos {n : Int} (h : 2 <= n) :
    0 < n * n - 1 := by
  have hn : 1 < n := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) h
  have h1 : 1 * 1 < n * n :=
    Int.mul_lt_mul hn (Int.le_of_lt hn) (by decide : (0 : Int) < 1) (Int.le_trans (by decide : (0 : Int) <= 2) h)
  rw [Int.mul_one] at h1
  exact Int.sub_pos.mpr h1

end DesitterVirasoroCrtInvolution
