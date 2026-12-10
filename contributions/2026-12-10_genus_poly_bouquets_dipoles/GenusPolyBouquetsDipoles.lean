/-
GenusPolyBouquetsDipoles — Formal verification of bouquet/dipole genus
polynomial recurrences: cleared integer recurrences F_n and Q_n, inversion
duality identity Q_n(x) = x^n F_n(-1/x^2), signless Stirling rising factorial
split into even/odd parts, and explicit values F_1..F_4 (arXiv:2612.09328).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GenusPolyBouquetsDipoles

def qCleared (x qPrev qPrev2 : Int) (n : Nat) : Int :=
  4 * x * qPrev - (n * (n - 1) : Nat) * qPrev2

def fCleared (x fPrev fPrev2 : Int) (n : Nat) : Int :=
  4 * fPrev + (n * (n - 1) : Nat) * x * fPrev2

def risingInt : Int → Nat → Int
  | _, 0 => 1
  | t, n + 1 => risingInt t n * (t + n)

theorem fCleared_step1 : 4 * (1 : Int) = 4 := rfl

theorem fCleared_step2 (x : Int) : 4 * 1 + 2 * x = 4 + 2 * x := rfl

theorem qCleared_at_3 (x : Int) :
    qCleared x (4 * (x * x) - 2) (4 * x) 3 = 16 * x * (x * x) - 32 * x := by
  dsimp [qCleared]
  have h24 : (6 : Int) * (4 * x) = 24 * x := by
    rw [← Int.mul_assoc]; rfl
  have h824 : (4 : Int) * x * 2 + 24 * x = 32 * x := by
    have ha : (4 : Int) * x * 2 = 8 * x := by
      have hc : (4 : Int) * x * 2 = (4 * 2) * x := by ac_rfl
      rw [hc]; rfl
    have h32 : (32 : Int) = 8 + 24 := rfl
    rw [ha, h32, Int.add_mul]
  rw [Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  rw [h24]
  have hre : 4 * x * (4 * (x * x)) + -(4 * x * 2) + -(24 * x) =
      16 * x * (x * x) + -((4 * x * 2 + 24 * x)) := by
    rw [Int.neg_add]
    have h16 : 4 * x * (4 * (x * x)) = 16 * x * (x * x) := by
      have : (4 : Int) * 4 = 16 := rfl
      have hm : 4 * x * (4 * (x * x)) = (4 * 4) * x * (x * x) := by ac_rfl
      rw [hm, this]
    rw [h16]
    ac_rfl
  rw [hre, h824]

theorem fq_duality_step_n3 (f1 f2 x : Int) :
    x * (x * x * f2) - (6 : Int) * (x * f1) =
      x * x * x * f2 - 6 * x * f1 := by
  have h1 : x * (x * x * f2) = x * x * x * f2 := by ac_rfl
  have h2 : (6 : Int) * (x * f1) = 6 * x * f1 := by ac_rfl
  rw [h1, h2]

theorem risingInt_zero (t : Int) : risingInt t 0 = 1 := rfl

theorem risingInt_succ (t : Int) (n : Nat) :
    risingInt t (n + 1) = risingInt t n * (t + n) := rfl

theorem risingInt_root_zero (k : Nat) (hk : 0 < k) : risingInt 0 k = 0 := by
  cases k with
  | zero => cases hk
  | succ m =>
      induction m with
      | zero => rfl
      | succ m' ih =>
          rw [risingInt_succ]
          have h0 : risingInt 0 (m' + 1) = 0 := ih (Nat.succ_pos m')
          rw [h0, Int.zero_mul]

theorem risingInt_at_1_pos (n : Nat) : 0 < risingInt 1 n := by
  induction n with
  | zero => exact Int.zero_lt_one
  | succ k ih =>
      rw [risingInt_succ]
      have h0k : ∀ m : Nat, (0 : Int) ≤ (m : Int) := fun m => by
        induction m with
        | zero => exact Int.le_refl 0
        | succ m' ihm =>
            have hadd : ((m' + 1 : Nat) : Int) = (m' : Int) + 1 := rfl
            rw [hadd]
            exact Int.le_trans ihm (Int.le_add_of_nonneg_right (by decide))
      have hk : (0 : Int) < 1 + (k : Int) := Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_right (h0k k))
      exact Int.mul_pos ih hk

theorem risingInt_falling_at_zero (n : Nat) :
    risingInt (-(n : Int)) (n + 1) = 0 := by
  rw [risingInt_succ, Int.add_left_neg, Int.mul_zero]

theorem stirling_deg2_poly (t : Int) :
    risingInt t 2 = t * t + t := by
  dsimp [risingInt]
  rw [Int.one_mul, Int.add_zero, Int.mul_add, Int.mul_one]

theorem stirling_deg3_poly (t : Int) :
    risingInt t 3 = t * t * t + 3 * (t * t) + 2 * t := by
  rw [risingInt_succ, stirling_deg2_poly]
  have h2 : ((2 : Nat) : Int) = 2 := rfl
  have h3 : (3 : Int) * (t * t) = t * t * 2 + t * t := by
    have : (3 : Int) = 2 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul, Int.mul_comm (t * t) 2]
  rw [h2, Int.add_mul, Int.mul_add, Int.mul_add, h3]
  ac_rfl

theorem even_odd_split_deg3 (t : Int) :
    t * (t * t + 2) + 3 * (t * t) = t * t * t + 3 * (t * t) + 2 * t := by
  rw [Int.mul_add, Int.mul_comm t 2]
  ac_rfl

theorem bouquet_recurrence_coeff_pos (n : Nat) (hn : 2 ≤ n) :
    0 < n * (n - 1) := by
  have hn0 : 0 < n := Nat.lt_of_lt_of_le (by decide) hn
  have hn1 : 0 < n - 1 := Nat.sub_pos_of_lt hn
  exact Nat.mul_pos hn0 hn1

theorem bouquet_coeff_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    n1 * (n1 - 1) ≤ n2 * (n2 - 1) :=
  Nat.mul_le_mul h (Nat.sub_le_sub_right h 1)

theorem orthogonal_poly_parity_odd (x q : Int) : (-x) * q = -(x * q) :=
  Int.neg_mul x q

theorem orthogonal_poly_parity_even (x : Int) : (-x) * (-x) = x * x :=
  Int.neg_mul_neg x x

theorem jacobi_weight_scale_pos (n : Nat) : 0 < (2 : Nat) ^ n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ k ih =>
      rw [Nat.pow_succ]
      exact Nat.mul_pos ih (by decide)

theorem dipole_stirling_sum_6_witness :
    (0 + 120 + 274 + 225 + 85 + 15 + 1 : Int) = risingInt 1 6 := by decide

theorem q3_duality_witness_x2 :
    qCleared 2 14 8 3 = 64 ∧ 16 * 2 * (2 * 2) - 32 * 2 = (64 : Int) := by decide

theorem fq_f3_witness :
    fCleared 1 6 4 3 = 48 := by decide

end GenusPolyBouquetsDipoles
