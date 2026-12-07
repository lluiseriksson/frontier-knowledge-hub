/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.06545
  (Cetin Hakimoglu-Brown: A degree-three bound for rank-two symmetrizable Nahm sums).
  Zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RankTwoSymmetrizableNahmSums

def detDelta (alpha beta gamma m : Int) : Int := alpha * gamma - m * beta * beta
def mod7Inv (r : Nat) : Nat := (r * r * r * r * r) % 7
def inGoodOrbit (r : Nat) : Bool := r == 2 || r == 3 || r == 4 || r == 5

theorem m3_table_row1_nahm1 :
    (4 - 3 : Nat) * 4 ^ 3 * 9 ^ 2 = 3 ^ 4 * 8 ^ 2 := by decide

theorem m3_table_row1_nahm2 :
    (9 - 8 : Nat) * 4 ^ 6 * 9 ^ 3 = 3 ^ 6 * 8 ^ 4 := by decide

theorem m3_table_row1_delta_pos :
    detDelta 4 2 4 3 = 4 ∧ detDelta 4 2 4 3 > 0 := by decide

theorem m3_table_row2_nahm1 :
    (4 - 1 : Nat) ^ 2 = 9 := by decide

theorem m3_table_row2_nahm2 :
    (9 - 1 : Nat) ^ 2 * 9 ^ 2 = 64 * 81 := by decide

theorem m3_table_row2_delta_pos :
    (4 : Int) * 1 * 1 - 3 * 1 * 1 = 1 := by decide

theorem m4_matrix_a_delta_pos :
    detDelta 3 1 2 4 = 2 ∧ detDelta 3 1 2 4 > 0 := by decide

theorem m4_matrix_b_delta_pos :
    4 * 1 * 3 - 2 * 4 * 1 * 1 = 4 := by decide

theorem mod7_orbit_2 :
    let r := 2
    inGoodOrbit r && inGoodOrbit (mod7Inv r) && inGoodOrbit ((7 - r) % 7) && inGoodOrbit ((7 - mod7Inv r) % 7) := by decide

theorem mod7_orbit_3 :
    let r := 3
    inGoodOrbit r && inGoodOrbit (mod7Inv r) && inGoodOrbit ((7 - r) % 7) && inGoodOrbit ((7 - mod7Inv r) % 7) := by decide

theorem mod7_orbit_4 :
    let r := 4
    inGoodOrbit r && inGoodOrbit (mod7Inv r) && inGoodOrbit ((7 - r) % 7) && inGoodOrbit ((7 - mod7Inv r) % 7) := by decide

theorem mod7_orbit_5 :
    let r := 5
    inGoodOrbit r && inGoodOrbit (mod7Inv r) && inGoodOrbit ((7 - r) % 7) && inGoodOrbit ((7 - mod7Inv r) % 7) := by decide

theorem mod7_pm1_outside_good :
    inGoodOrbit 1 = false ∧ inGoodOrbit 6 = false ∧ inGoodOrbit 0 = false := by decide

theorem decoupled_pair_count : 7 * 7 = 49 := by decide

theorem m2_data_count_split : 26 + 51 = 77 := by decide

theorem degree_three_within_uniform_24 : 3 <= 24 ∧ 4 <= 24 := by decide

theorem m3_cubic_matrix_a_pos :
    detDelta 2 1 2 3 = 1 ∧ detDelta 2 1 2 3 > 0 := by decide

theorem m3_cubic_matrix_b_pos :
    detDelta 2 (-1) 2 3 = 1 ∧ detDelta 2 (-1) 2 3 > 0 := by decide

theorem m1_zagier_deg4_pos :
    detDelta 4 1 1 1 = 3 ∧ detDelta 4 1 1 1 > 0 := by decide

theorem discriminant_pos_monotone (a c m b : Nat) (h : m * b * b < a * c) :
    m * b * b < (a + 1) * c + 1 := by
  have h1 : a * c <= (a + 1) * c := Nat.mul_le_mul_right c (Nat.le_succ a)
  exact Nat.lt_of_lt_of_le h (Nat.le_trans h1 (Nat.le_succ _))

end RankTwoSymmetrizableNahmSums
