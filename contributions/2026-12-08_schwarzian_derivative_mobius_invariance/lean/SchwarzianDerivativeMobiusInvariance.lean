/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11331
  Behtash — Schwarzian Jet Numerator & Gauge-Orbit Saddle Positivity
  (20 theorems, Init-only).
-/

namespace SchwarzianDerivativeMobiusInvariance

def schwJet (fp fpp fppp : Int) : Int := 2 * fppp * fp - 3 * (fpp * fpp)

def caNum (a : Int) : Int := a * a + 1 - 2 * a

def prefactorDen (ca : Int) : Int := (1 + ca) * (1 + ca)

theorem schw_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem schwJet_affine (fp : Int) : schwJet fp 0 0 = 0 := by
  unfold schwJet
  rw [Int.mul_zero 2, Int.zero_mul fp, Int.mul_zero 0, Int.mul_zero 3, Int.sub_self]

theorem schwJet_mobius_pole (k g det : Int) :
    schwJet (det * k) (-2 * g * det * k * k) (6 * g * g * det * (k * k * k)) =
      2 * (6 * g * g * det * (k * k * k)) * (det * k) -
        3 * ((-2 * g * det * k * k) * (-2 * g * det * k * k)) := rfl

theorem schwJet_mobius_pole1 (g : Int) : schwJet 1 (-2 * g) (6 * g * g) = 0 := by
  unfold schwJet
  rw [Int.mul_one]
  have h1 : 2 * (6 * g * g) = 12 * (g * g) := by
    rw [Int.mul_assoc 6 g g, <- Int.mul_assoc 2 6 (g * g)]
    rfl
  have h2 : 3 * (-2 * g * (-2 * g)) = 12 * (g * g) := by
    rw [Int.neg_mul 2 g, Int.neg_mul_neg (2 * g) (2 * g)]
    rw [Int.mul_assoc 2 g (2 * g), <- Int.mul_assoc g 2 g, Int.mul_comm g 2, Int.mul_assoc 2 g g]
    rw [<- Int.mul_assoc 2 2 (g * g), <- Int.mul_assoc 3 (2 * 2) (g * g)]
    rfl
  rw [h1, h2, Int.sub_self]

theorem schwJet_nonpos_concave {fp fpp fppp : Int} (h : fppp * fp <= 0) :
    schwJet fp fpp fppp <= 0 := by
  unfold schwJet
  have h1 : 2 * fppp * fp <= 0 := by
    rw [Int.mul_assoc 2 fppp fp]
    exact Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt (by decide : (0 : Int) < 2)) h
  have h2 : 0 <= 3 * (fpp * fpp) :=
    Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 3)) (schw_sq_nonneg fpp)
  exact Int.sub_nonpos_of_le (Int.le_trans h1 h2)

theorem schwJet_scale_f (c fp fpp fppp : Int) :
    schwJet (c * fp) (c * fpp) (c * fppp) = c * c * schwJet fp fpp fppp := by
  unfold schwJet
  have h1 : 2 * (c * fppp) * (c * fp) = (c * c) * (2 * fppp * fp) := by
    rw [<- Int.mul_assoc 2 c fppp, Int.mul_comm 2 c, Int.mul_assoc c 2 fppp]
    rw [<- Int.mul_assoc (c * (2 * fppp)) c fp, Int.mul_assoc c (2 * fppp) c]
    rw [Int.mul_comm (2 * fppp) c, <- Int.mul_assoc c c (2 * fppp)]
    rw [Int.mul_assoc (c * c) (2 * fppp) fp]
  have h2 : 3 * ((c * fpp) * (c * fpp)) = (c * c) * (3 * (fpp * fpp)) := by
    rw [Int.mul_assoc c fpp (c * fpp), <- Int.mul_assoc fpp c fpp, Int.mul_comm fpp c]
    rw [Int.mul_assoc c fpp fpp, <- Int.mul_assoc c c (fpp * fpp)]
    rw [<- Int.mul_assoc 3 (c * c) (fpp * fpp), Int.mul_comm 3 (c * c), Int.mul_assoc (c * c) 3 (fpp * fpp)]
  rw [h1, h2, <- Int.mul_sub (c * c) (2 * fppp * fp) (3 * (fpp * fpp))]

theorem schwJet_mono_fppp {fp fpp p1 p2 : Int} (hf : 0 <= fp) (hp : p1 <= p2) :
    schwJet fp fpp p1 <= schwJet fp fpp p2 :=
  Int.sub_le_sub_right
    (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hp (Int.le_of_lt (by decide : (0 : Int) < 2))) hf)
    (3 * (fpp * fpp))

theorem caNum_eq_sq (a : Int) : caNum a = (a - 1) * (a - 1) := by
  unfold caNum
  rw [Int.sub_mul a 1 (a - 1), Int.mul_sub a a 1, Int.one_mul, Int.mul_one]
  rw [@Int.sub_eq_add_neg (a * a - a) (a - 1), @Int.neg_sub a 1]
  rw [@Int.sub_eq_add_neg (a * a) a, @Int.sub_eq_add_neg 1 a]
  rw [Int.add_assoc (a * a) (-a) (1 + -a), Int.add_comm (-a) (1 + -a), Int.add_assoc 1 (-a) (-a)]
  rw [<- Int.add_assoc (a * a) 1 (-a + -a), <- @Int.neg_add a a, <- Int.two_mul a]
  rw [Int.sub_eq_add_neg]

theorem caNum_nonneg (a : Int) : 0 <= caNum a := by
  rw [caNum_eq_sq]
  exact schw_sq_nonneg (a - 1)

theorem caNum_zero_self_dual : caNum 1 = 0 := rfl

theorem caNum_pos {a : Int} (h : 1 < a) : 0 < caNum a := by
  rw [caNum_eq_sq]
  exact Int.mul_pos (Int.sub_pos_of_lt h) (Int.sub_pos_of_lt h)

theorem prefactorDen_nonneg (ca : Int) : 0 <= prefactorDen ca :=
  schw_sq_nonneg (1 + ca)

theorem prefactorDen_ge_four {ca : Int} (h : 1 <= ca) : 4 <= prefactorDen ca := by
  unfold prefactorDen
  have h2 : 2 <= 1 + ca := Int.add_le_add_left h 1
  have hm := Int.mul_le_mul h2 h2 (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.le_trans (Int.le_of_lt (by decide : (0 : Int) < 2)) h2)
  exact hm

theorem prefactorDen_mono {c1 c2 : Int} (hc : 0 <= 1 + c1) (h : c1 <= c2) :
    prefactorDen c1 <= prefactorDen c2 := by
  unfold prefactorDen
  have h1 : 1 + c1 <= 1 + c2 := Int.add_le_add_left h 1
  exact Int.mul_le_mul h1 h1 hc (Int.le_trans hc h1)

theorem schwJet_neg_fpp (fp fpp fppp : Int) : schwJet fp (-fpp) fppp = schwJet fp fpp fppp := by
  unfold schwJet
  rw [Int.neg_mul_neg fpp fpp]

theorem caNum_rec_symm (a : Int) : caNum a = caNum (2 - a) := by
  rw [caNum_eq_sq, caNum_eq_sq]
  have h : 2 - a - 1 = -(a - 1) := by
    rw [@Int.sub_eq_add_neg 2 a, @Int.sub_eq_add_neg (2 + -a) 1, @Int.neg_sub a 1]
    rw [Int.add_comm 2 (-a), Int.add_assoc (-a) 2 (-1)]
    have h21 : (2 : Int) + -1 = 1 := rfl
    rw [h21, @Int.sub_eq_add_neg 1 a, Int.add_comm (-a) 1]
  rw [h, Int.neg_mul_neg]

theorem schwJet_sample_vanish : schwJet 1 (-4) 24 = 0 := rfl

theorem caNum_sample : caNum 3 = 4 := rfl

theorem prefactorDen_sample : prefactorDen 1 = 4 := rfl

theorem prefactorDen_zero : prefactorDen 0 = 1 := rfl

end SchwarzianDerivativeMobiusInvariance
