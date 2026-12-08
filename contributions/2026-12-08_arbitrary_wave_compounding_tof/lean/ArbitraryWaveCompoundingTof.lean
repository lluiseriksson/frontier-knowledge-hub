/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11589
  Belgharbi et al. — Arbitrary Wave Compounding for 4D Transcranial fUS
  (20 theorems, Init-only).
-/

namespace ArbitraryWaveCompoundingTof

def sqDist3 (x y z ax ay az : Int) : Int :=
  (x - ax) * (x - ax) + (y - ay) * (y - ay) + (z - az) * (z - az)

def roundTripNum (tx rx : Int) : Int := tx + rx

def minGeom2 (a b : Int) : Int := if a <= b then a else b

theorem awc_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hmul : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem sqDist3_nonneg (x y z ax ay az : Int) :
    0 <= sqDist3 x y z ax ay az := by
  unfold sqDist3
  exact Int.add_nonneg
    (Int.add_nonneg (awc_sq_nonneg _) (awc_sq_nonneg _))
    (awc_sq_nonneg _)

theorem sqDist3_self (x y z : Int) : sqDist3 x y z x y z = 0 := by
  unfold sqDist3
  rw [Int.sub_self x, Int.sub_self y, Int.sub_self z, Int.mul_zero]
  rfl

theorem sqDist3_symm (x y z ax ay az : Int) :
    sqDist3 x y z ax ay az = sqDist3 ax ay az x y z := by
  unfold sqDist3
  have hx : (x - ax) * (x - ax) = (ax - x) * (ax - x) := by
    rw [<- Int.neg_sub ax x, Int.neg_mul_neg]
  have hy : (y - ay) * (y - ay) = (ay - y) * (ay - y) := by
    rw [<- Int.neg_sub ay y, Int.neg_mul_neg]
  have hz : (z - az) * (z - az) = (az - z) * (az - z) := by
    rw [<- Int.neg_sub az z, Int.neg_mul_neg]
  rw [hx, hy, hz]

theorem sqDist3_ge_dx (x y z ax ay az : Int) :
    (x - ax) * (x - ax) <= sqDist3 x y z ax ay az := by
  unfold sqDist3
  have hyz : 0 <= (y - ay) * (y - ay) + (z - az) * (z - az) :=
    Int.add_nonneg (awc_sq_nonneg _) (awc_sq_nonneg _)
  rw [Int.add_assoc]
  have h : (x - ax) * (x - ax) + 0 <= (x - ax) * (x - ax) + ((y - ay) * (y - ay) + (z - az) * (z - az)) :=
    Int.add_le_add_left hyz _
  rw [Int.add_zero] at h
  exact h

theorem sqDist3_ge_dz (x y z ax ay az : Int) :
    (z - az) * (z - az) <= sqDist3 x y z ax ay az := by
  unfold sqDist3
  have hxy : 0 <= (x - ax) * (x - ax) + (y - ay) * (y - ay) :=
    Int.add_nonneg (awc_sq_nonneg _) (awc_sq_nonneg _)
  have h : 0 + (z - az) * (z - az) <= ((x - ax) * (x - ax) + (y - ay) * (y - ay)) + (z - az) * (z - az) :=
    Int.add_le_add_right hxy _
  rw [Int.zero_add] at h
  exact h

theorem sqDist3_trans_z (x y z ax ay az s : Int) :
    sqDist3 (x + s) (y + s) (z + s) (ax + s) (ay + s) (az + s) = sqDist3 x y z ax ay az := by
  unfold sqDist3
  have hx : x + s - (ax + s) = x - ax := Int.add_sub_add_right x s ax
  have hy : y + s - (ay + s) = y - ay := Int.add_sub_add_right y s ay
  have hz : z + s - (az + s) = z - az := Int.add_sub_add_right z s az
  rw [hx, hy, hz]

theorem awc_quad_double (a b : Int) :
    (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
  rw [@Int.sub_eq_add_neg a b]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul b b, Int.neg_neg]
  have hba : b * a = a * b := Int.mul_comm b a
  rw [hba]
  have hsub : (a * a + -(a * b)) + (-(a * b) + b * b) = (a * a + b * b) + (-(a * b) + -(a * b)) := by
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b)]
    rw [<- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_comm (-(a * b) + -(a * b)) (b * b)]
    rw [<- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  have hadd : (a * a + a * b) + (a * b + b * b) = (a * a + b * b) + (a * b + a * b) := by
    rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
    rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [hadd, hsub]
  rw [Int.add_assoc (a * a + b * b) (a * b + a * b) ((a * a + b * b) + (-(a * b) + -(a * b)))]
  rw [Int.add_comm (a * a + b * b) (-(a * b) + -(a * b))]
  rw [<- Int.add_assoc (a * b + a * b) (-(a * b) + -(a * b)) (a * a + b * b)]
  rw [<- @Int.neg_add (a * b) (a * b), Int.add_right_neg, Int.zero_add]
  rw [<- Int.two_mul (a * a + b * b)]

theorem awc_triangle_sq1 (a b c : Int) : (a - c) * (a - c) <= 2 * ((a - b) * (a - b) + (b - c) * (b - c)) := by
  have hd : a - c = (a - b) + (b - c) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc a (-b) (b + -c), <- Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]
  rw [hd]
  have hsq := awc_quad_double (a - b) (b - c)
  have hnn : 0 <= ((a - b) - (b - c)) * ((a - b) - (b - c)) := awc_sq_nonneg _
  have hle : ((a - b) + (b - c)) * ((a - b) + (b - c)) + 0 <=
      ((a - b) + (b - c)) * ((a - b) + (b - c)) + ((a - b) - (b - c)) * ((a - b) - (b - c)) :=
    Int.add_le_add_left hnn _
  rw [Int.add_zero, hsq] at hle
  exact hle

theorem roundTripNum_nonneg {tx rx : Int} (htx : 0 <= tx) (hrx : 0 <= rx) :
    0 <= roundTripNum tx rx := Int.add_nonneg htx hrx

theorem roundTripNum_ge_tx {tx rx : Int} (hrx : 0 <= rx) :
    tx <= roundTripNum tx rx := by
  unfold roundTripNum
  have h := Int.add_le_add_left hrx tx
  rw [Int.add_zero] at h
  exact h

theorem roundTripNum_ge_rx {tx rx : Int} (htx : 0 <= tx) :
    rx <= roundTripNum tx rx := by
  unfold roundTripNum
  have h := Int.add_le_add_right htx rx
  rw [Int.zero_add] at h
  exact h

theorem roundTripNum_comm (tx rx : Int) :
    roundTripNum tx rx = roundTripNum rx tx := Int.add_comm tx rx

theorem roundTripNum_mono {t1 t2 r1 r2 : Int} (ht : t1 <= t2) (hr : r1 <= r2) :
    roundTripNum t1 r1 <= roundTripNum t2 r2 := Int.add_le_add ht hr

theorem minGeom2_le_left (a b : Int) : minGeom2 a b <= a := by
  unfold minGeom2
  split
  · next _ => exact Int.le_refl a
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem minGeom2_le_right (a b : Int) : minGeom2 a b <= b := by
  unfold minGeom2
  split
  · next h => exact h
  · next _ => exact Int.le_refl b

theorem minGeom2_comm (a b : Int) : minGeom2 a b = minGeom2 b a := by
  unfold minGeom2
  split
  · next hab =>
    split
    · next hba => exact Int.le_antisymm hab hba
    · rfl
  · next hnab =>
    split
    · rfl
    · next hnba => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hnab)) hnba

theorem minGeom2_idem (a : Int) : minGeom2 a a = a := by
  unfold minGeom2
  split
  · rfl
  · next hn => exact absurd (Int.le_refl a) hn

theorem sound_speed_1540_pos : (0 : Int) < 1540 := by decide

theorem sqDist3_unit_sample : sqDist3 3 4 0 0 0 0 = 25 := rfl

end ArbitraryWaveCompoundingTof
