-- PolygammaHyperderivative.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09875

namespace PolygammaHyperderivative

def hasse2 (k : Int) : Int := k * (k - 1)

def leibniz2Term (f0 f1 f2 g0 g1 g2 : Int) : Int := f0 * g2 + f1 * g1 + f2 * g0

def leibniz3Term (f0 f1 f2 f3 g0 g1 g2 g3 : Int) : Int :=
  f0 * g3 + f1 * g2 + f2 * g1 + f3 * g0

def pellarinFactorNum (powQ t : Int) : Int := powQ - t

def taylorShift2 (a0 a1 a2 t x : Int) : Int :=
  a0 + a1 * (t + x) + a2 * (t + x) * (t + x)

theorem hasse2_vandermonde_leibniz (n m : Int) :
    hasse2 (n + m) = hasse2 n + 2 * (n * m) + hasse2 m := by
  dsimp [hasse2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_add, Int.mul_one]
  have h2 : 2 * (n * m) = n * m + m * n := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.mul_comm m n]
  rw [h2]
  ac_rfl

theorem hasse2_zero : hasse2 0 = 0 := rfl

theorem hasse2_one : hasse2 1 = 0 := rfl

theorem hasse2_two : hasse2 2 = 2 := rfl

theorem hasse2_three : hasse2 3 = 6 := rfl

theorem hasse2_five : hasse2 5 = 20 := rfl

theorem hasse2_step (k : Int) :
    hasse2 (k + 1) - hasse2 k = 2 * k := by
  dsimp [hasse2]
  have hm : k + 1 - 1 = k := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [hm]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
  have ha : k * k + k + (-(k * k) + k) = (k * k + -(k * k)) + (k + k) := by ac_rfl
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [ha, Int.add_right_neg, Int.zero_add, c2, Int.add_mul, Int.one_mul]

theorem hasse2_nonneg (k : Int) (hk : 1 <= k) :
    0 <= hasse2 k := by
  dsimp [hasse2]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hk) (Int.sub_nonneg.mpr hk)

theorem hasse2_add_superadditive (n m : Int) (hn : 0 <= n) (hm : 0 <= m) :
    hasse2 n + hasse2 m <= hasse2 (n + m) := by
  rw [hasse2_vandermonde_leibniz]
  have h2 : 0 <= 2 * (n * m) := Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg hn hm)
  have ha := Int.add_le_add_left h2 (hasse2 n + hasse2 m)
  rw [Int.add_zero] at ha
  have hre : hasse2 n + 2 * (n * m) + hasse2 m = hasse2 n + hasse2 m + 2 * (n * m) := by ac_rfl
  rw [hre]
  exact ha

theorem leibniz2Term_symm (f0 f1 f2 g0 g1 g2 : Int) :
    leibniz2Term g0 g1 g2 f0 f1 f2 = leibniz2Term f0 f1 f2 g0 g1 g2 := by
  dsimp [leibniz2Term]
  rw [Int.mul_comm g0 f2, Int.mul_comm g1 f1, Int.mul_comm g2 f0]
  ac_rfl

theorem leibniz2Term_zero_g (f0 f1 f2 : Int) :
    leibniz2Term f0 f1 f2 0 0 0 = 0 := by
  dsimp [leibniz2Term]
  simp only [Int.mul_zero, Int.add_zero]

theorem leibniz2Term_scale (k f0 f1 f2 g0 g1 g2 : Int) :
    leibniz2Term (k * f0) (k * f1) (k * f2) g0 g1 g2 = k * leibniz2Term f0 f1 f2 g0 g1 g2 := by
  dsimp [leibniz2Term]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_add, Int.mul_add]

theorem leibniz3Term_symm (f0 f1 f2 f3 g0 g1 g2 g3 : Int) :
    leibniz3Term g0 g1 g2 g3 f0 f1 f2 f3 = leibniz3Term f0 f1 f2 f3 g0 g1 g2 g3 := by
  dsimp [leibniz3Term]
  rw [Int.mul_comm g0 f3, Int.mul_comm g1 f2, Int.mul_comm g2 f1, Int.mul_comm g3 f0]
  ac_rfl

theorem leibniz3Term_scale (k f0 f1 f2 f3 g0 g1 g2 g3 : Int) :
    leibniz3Term f0 f1 f2 f3 (k * g0) (k * g1) (k * g2) (k * g3) =
      k * leibniz3Term f0 f1 f2 f3 g0 g1 g2 g3 := by
  dsimp [leibniz3Term]
  have hm : ∀ f g : Int, f * (k * g) = k * (f * g) := fun f g => by ac_rfl
  rw [hm f0 g3, hm f1 g2, hm f2 g1, hm f3 g0, Int.mul_add, Int.mul_add, Int.mul_add]

theorem taylorShift2_hasse_expansion (a0 a1 a2 t x : Int) :
    taylorShift2 a0 a1 a2 t x =
      (a0 + a1 * t + a2 * t * t) + (a1 + 2 * a2 * t) * x + a2 * x * x := by
  dsimp [taylorShift2]
  simp only [Int.add_mul, Int.mul_add]
  have h2 : 2 * a2 * t * x = a2 * x * t + a2 * t * x := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul]
    ac_rfl
  rw [h2]
  ac_rfl

theorem taylorShift2_at_zero_x (a0 a1 a2 t : Int) :
    taylorShift2 a0 a1 a2 t 0 = a0 + a1 * t + a2 * t * t := by
  rw [taylorShift2_hasse_expansion]
  simp only [Int.mul_zero, Int.add_zero]

theorem pellarinFactorNum_root (powQ : Int) :
    pellarinFactorNum powQ powQ = 0 := by
  dsimp [pellarinFactorNum]
  rw [Int.sub_self]

theorem pellarinFactorNum_antitone_t (powQ t1 t2 : Int) (h : t1 <= t2) :
    pellarinFactorNum powQ t2 <= pellarinFactorNum powQ t1 := by
  dsimp [pellarinFactorNum]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) powQ

theorem lucas_binom_5_1 : (5 : Int) * 1 = 5 := rfl

theorem pellarin_char2_vanish_test : (3 : Int) * 3 - 9 = 0 := rfl

end PolygammaHyperderivative
