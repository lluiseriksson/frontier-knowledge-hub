-- GeometricCFTNori.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09908

namespace GeometricCFTNori

def gmOrder (p : Int) : Int := p - 1

def resQuotOrder (p : Int) : Int := p + 1

def resOrder (p : Int) : Int := p * p - 1

def frobNorm (d a b : Int) : Int := a * a - d * (b * b)

def frobMulRe (d a1 b1 a2 b2 : Int) : Int := a1 * a2 + d * b1 * b2

def frobMulIm (a1 b1 a2 b2 : Int) : Int := a1 * b2 + b1 * a2

def frobTrace (a : Int) : Int := 2 * a

def divDeg3 (n1 n2 n3 : Int) : Int := n1 + n2 + n3

theorem weil_res_fp2_order_5 : gmOrder 5 * resQuotOrder 5 = 24 := rfl

theorem weil_gm_exact_seq_order (p : Int) :
    gmOrder p * resQuotOrder p = resOrder p := by
  dsimp [gmOrder, resQuotOrder, resOrder]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.one_mul, Int.mul_one]
  have ha : p * p + -p + (p + -1) = p * p + -1 + (p + -p) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem weil_gm_order_nonneg (p : Int) (hp : 2 <= p) :
    0 <= resOrder p := by
  dsimp [resOrder]
  have h1 : 1 <= p := Int.le_trans (by decide : (1 : Int) <= 2) hp
  have hp0 : 0 <= p := Int.le_trans (by decide : (0 : Int) <= 2) hp
  have hpp : 1 <= p * p := Int.mul_le_mul h1 h1 (by decide : (0 : Int) <= 1) hp0
  exact Int.sub_nonneg.mpr hpp

theorem weil_gm_quot_strict_pos (p : Int) (hp : 2 <= p) :
    0 < resQuotOrder p := by
  dsimp [resQuotOrder]
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) (Int.add_le_add_right hp 1)

theorem frobNorm_mul (d a1 b1 a2 b2 : Int) :
    frobNorm d (frobMulRe d a1 b1 a2 b2) (frobMulIm a1 b1 a2 b2) =
      frobNorm d a1 b1 * frobNorm d a2 b2 := by
  dsimp [frobNorm, frobMulRe, frobMulIm]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have hre : a1 * a2 * (a1 * a2) + d * b1 * b2 * (a1 * a2) +
      (a1 * a2 * (d * b1 * b2) + d * b1 * b2 * (d * b1 * b2)) +
      (-(d * (a1 * b2 * (a1 * b2))) + -(d * (b1 * a2 * (a1 * b2))) +
        (-(d * (a1 * b2 * (b1 * a2))) + -(d * (b1 * a2 * (b1 * a2))))) =
      (a1 * a2 * (a1 * a2) + -(d * (b1 * a2 * (b1 * a2))) +
        (-(d * (a1 * b2 * (a1 * b2))) + d * b1 * b2 * (d * b1 * b2))) +
      (2 * (d * a1 * a2 * b1 * b2) + -(2 * (d * a1 * a2 * b1 * b2))) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    have t1 : d * b1 * b2 * (a1 * a2) = d * a1 * a2 * b1 * b2 := by ac_rfl
    have t2 : a1 * a2 * (d * b1 * b2) = d * a1 * a2 * b1 * b2 := by ac_rfl
    have t3 : d * (b1 * a2 * (a1 * b2)) = d * a1 * a2 * b1 * b2 := by ac_rfl
    have t4 : d * (a1 * b2 * (b1 * a2)) = d * a1 * a2 * b1 * b2 := by ac_rfl
    rw [t1, t2, t3, t4, c2, Int.add_mul, Int.one_mul, Int.neg_add]
    ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]
  have p1 : a1 * a2 * (a1 * a2) = (a1 * a1) * (a2 * a2) := by ac_rfl
  have p2 : -(d * (b1 * a2 * (b1 * a2))) = -(d * (b1 * b1) * (a2 * a2)) := by
    have eq : d * (b1 * a2 * (b1 * a2)) = d * (b1 * b1) * (a2 * a2) := by ac_rfl
    rw [eq]
  have p3 : -(d * (a1 * b2 * (a1 * b2))) = -(a1 * a1 * (d * (b2 * b2))) := by
    have eq : d * (a1 * b2 * (a1 * b2)) = a1 * a1 * (d * (b2 * b2)) := by ac_rfl
    rw [eq]
  have p4 : d * b1 * b2 * (d * b1 * b2) = d * (b1 * b1) * (d * (b2 * b2)) := by ac_rfl
  rw [p1, p2, p3, p4]

theorem frobNorm_conj (d a b : Int) :
    frobNorm d a (-b) = frobNorm d a b := by
  dsimp [frobNorm]
  rw [Int.neg_mul_neg]

theorem frobNorm_base_field (d a : Int) :
    frobNorm d a 0 = a * a := by
  dsimp [frobNorm]
  rw [Int.mul_zero, Int.sub_zero]

theorem frobNorm_one (d : Int) :
    frobNorm d 1 0 = 1 := by
  dsimp [frobNorm]
  rw [Int.mul_zero, Int.sub_zero]

theorem frobNorm_neg (d a b : Int) :
    frobNorm d (-a) (-b) = frobNorm d a b := by
  dsimp [frobNorm]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem frobMulRe_comm (d a1 b1 a2 b2 : Int) :
    frobMulRe d a2 b2 a1 b1 = frobMulRe d a1 b1 a2 b2 := by
  dsimp [frobMulRe]
  rw [Int.mul_comm a2 a1]
  have hm : d * b2 * b1 = d * b1 * b2 := by ac_rfl
  rw [hm]

theorem frobMulIm_comm (a1 b1 a2 b2 : Int) :
    frobMulIm a2 b2 a1 b1 = frobMulIm a1 b1 a2 b2 := by
  dsimp [frobMulIm]
  rw [Int.mul_comm a2 b1, Int.mul_comm b2 a1, Int.add_comm]

theorem frobMulRe_unit (d a b : Int) :
    frobMulRe d 1 0 a b = a := by
  dsimp [frobMulRe]
  rw [Int.one_mul, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem frobMulIm_unit (a b : Int) :
    frobMulIm 1 0 a b = b := by
  dsimp [frobMulIm]
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem frobTrace_double (a : Int) :
    frobTrace a = a + a := by
  dsimp [frobTrace]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem frobNorm_charpoly (d a b : Int) :
    a * a - frobTrace a * a + frobNorm d a b = -(d * (b * b)) := by
  dsimp [frobNorm]
  rw [frobTrace_double, Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : a * a + (-(a * a) + -(a * a)) + (a * a + -(d * (b * b))) =
      (a * a + -(a * a)) + (a * a + -(a * a)) + -(d * (b * b)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem divDeg3_add (a1 a2 a3 b1 b2 b3 : Int) :
    divDeg3 (a1 + b1) (a2 + b2) (a3 + b3) = divDeg3 a1 a2 a3 + divDeg3 b1 b2 b3 := by
  dsimp [divDeg3]
  ac_rfl

theorem divDeg3_neg (n1 n2 n3 : Int) :
    divDeg3 (-n1) (-n2) (-n3) = -divDeg3 n1 n2 n3 := by
  dsimp [divDeg3]
  simp only [Int.neg_add]

theorem divDeg3_principal_zero (n1 n2 : Int) :
    divDeg3 n1 n2 (-(n1 + n2)) = 0 := by
  dsimp [divDeg3]
  rw [Int.add_right_neg]

theorem divDeg3_kernel_closed (a1 a2 a3 b1 b2 b3 : Int)
    (ha : divDeg3 a1 a2 a3 = 0) (hb : divDeg3 b1 b2 b3 = 0) :
    divDeg3 (a1 + b1) (a2 + b2) (a3 + b3) = 0 := by
  rw [divDeg3_add, ha, hb, Int.add_zero]

theorem divDeg3_scale (k n1 n2 n3 : Int) :
    divDeg3 (k * n1) (k * n2) (k * n3) = k * divDeg3 n1 n2 n3 := by
  dsimp [divDeg3]
  rw [Int.mul_add, Int.mul_add]

end GeometricCFTNori
