/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11275
  Pierro & Spallicci — Peters-Mathews Eccentric Enhancement & Binary Mass Factor
  (20 theorems, Init-only).
-/

namespace PetersMathewsEccentricDecay

def pmPoly (u : Int) : Int := 96 + 292 * u + 37 * (u * u)

def chirpMassFactor (m1 m2 : Int) : Int := m1 * m2 * (m1 + m2)

theorem pmPoly_circular : pmPoly 0 = 96 := rfl

theorem pmPoly_unit : pmPoly 1 = 425 := rfl

theorem pmPoly_even_e (e : Int) : pmPoly ((-e) * (-e)) = pmPoly (e * e) := by
  rw [Int.neg_mul_neg]

theorem pmPoly_ge_circular {u : Int} (h : 0 <= u) : 96 <= pmPoly u := by
  unfold pmPoly
  have h1 : 0 <= 292 * u := Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 292)) h
  have h2 : 0 <= 37 * (u * u) :=
    Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 37)) (Int.mul_nonneg h h)
  have h3 : 96 <= 96 + 292 * u := Int.le_add_of_nonneg_right h1
  exact Int.le_trans h3 (Int.le_add_of_nonneg_right h2)

theorem pmPoly_pos {u : Int} (h : 0 <= u) : 0 < pmPoly u :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 96) (pmPoly_ge_circular h)

theorem pmPoly_mono {u1 u2 : Int} (h0 : 0 <= u1) (h : u1 <= u2) :
    pmPoly u1 <= pmPoly u2 := by
  unfold pmPoly
  have hm1 : 292 * u1 <= 292 * u2 :=
    Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 292))
  have hsq : u1 * u1 <= u2 * u2 :=
    Int.mul_le_mul h h h0 (Int.le_trans h0 h)
  have hm2 : 37 * (u1 * u1) <= 37 * (u2 * u2) :=
    Int.mul_le_mul_of_nonneg_left hsq (Int.le_of_lt (by decide : (0 : Int) < 37))
  exact Int.add_le_add (Int.add_le_add_left hm1 96) hm2

theorem pmPoly_le_unit {u : Int} (h0 : 0 <= u) (h1 : u <= 1) : pmPoly u <= 425 := by
  have hm := pmPoly_mono h0 h1
  rw [pmPoly_unit] at hm
  exact hm

theorem pmPoly_diff_nonneg {u : Int} (h : 0 <= u) : 0 <= pmPoly u - 96 :=
  Int.sub_nonneg_of_le (pmPoly_ge_circular h)

theorem pmPoly_above_linear {u : Int} (h : 0 <= u) : 96 + 292 * u <= pmPoly u := by
  unfold pmPoly
  exact Int.le_add_of_nonneg_right
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 37)) (Int.mul_nonneg h h))

theorem chirpMassFactor_symm (m1 m2 : Int) : chirpMassFactor m1 m2 = chirpMassFactor m2 m1 := by
  unfold chirpMassFactor
  rw [Int.mul_comm m1 m2, Int.add_comm m1 m2]

theorem chirpMassFactor_zero_left (m2 : Int) : chirpMassFactor 0 m2 = 0 := by
  unfold chirpMassFactor
  rw [Int.zero_mul, Int.zero_mul]

theorem chirpMassFactor_zero_right (m1 : Int) : chirpMassFactor m1 0 = 0 := by
  unfold chirpMassFactor
  rw [Int.mul_zero, Int.zero_mul]

theorem chirpMassFactor_equal (m : Int) : chirpMassFactor m m = 2 * (m * (m * m)) := by
  unfold chirpMassFactor
  rw [<- Int.two_mul m, Int.mul_comm (m * m) (2 * m), Int.mul_assoc 2 m (m * m)]

theorem chirpMassFactor_nonneg {m1 m2 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= chirpMassFactor m1 m2 :=
  Int.mul_nonneg (Int.mul_nonneg h1 h2) (Int.add_nonneg h1 h2)

theorem chirpMassFactor_pos {m1 m2 : Int} (h1 : 0 < m1) (h2 : 0 < m2) :
    0 < chirpMassFactor m1 m2 :=
  Int.mul_pos (Int.mul_pos h1 h2) (Int.add_pos h1 h2)

theorem chirpMassFactor_mono_left {m1a m1b m2 : Int} (h0 : 0 <= m1a) (h : m1a <= m1b) (h2 : 0 <= m2) :
    chirpMassFactor m1a m2 <= chirpMassFactor m1b m2 := by
  unfold chirpMassFactor
  have hp1 : m1a * m2 <= m1b * m2 := Int.mul_le_mul_of_nonneg_right h h2
  have hp2 : m1a + m2 <= m1b + m2 := Int.add_le_add_right h m2
  exact Int.mul_le_mul hp1 hp2 (Int.add_nonneg h0 h2) (Int.mul_nonneg (Int.le_trans h0 h) h2)

theorem chirpMassFactor_mono_right {m1 m2a m2b : Int} (h1 : 0 <= m1) (h0 : 0 <= m2a) (h : m2a <= m2b) :
    chirpMassFactor m1 m2a <= chirpMassFactor m1 m2b := by
  rw [chirpMassFactor_symm m1 m2a, chirpMassFactor_symm m1 m2b]
  exact chirpMassFactor_mono_left h0 h h1

theorem pmPoly_half_scaled : pmPoly 1 - pmPoly 0 = 329 := rfl

theorem chirpMassFactor_sample_equal : chirpMassFactor 14 14 = 5488 := rfl

theorem chirpMassFactor_sample_asym : chirpMassFactor 36 29 = 67860 := rfl

end PetersMathewsEccentricDecay
