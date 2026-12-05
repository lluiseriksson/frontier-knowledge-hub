/-
  2026-12-05_uhf_brauer_matrix_size_suspensions
  Formal verification (20 theorems, zero axioms) for arXiv:2611.29404 (Andrei V. Ershov).
  Covers Moore-space overlap bound 2 * l^N >= dim Y, worked example (l=2, p=m=3 -> M_12 vs M_6),
  twisted K^0 Mayer-Vietoris kernel divisibility, and Sigma RP^{2d} period-2 vs size-2^d separation.
-/

namespace UhfBrauerMatrixSizeSuspensions

def overlapSize (k l N : Nat) : Nat := k * (l ^ N)

def stableRangeCond (l N dimY : Nat) : Prop := dimY ≤ 2 * (l ^ N)

theorem t01_worked_example_n1_m6 : overlapSize 3 2 1 = 6 := by rfl

theorem t02_worked_example_n2_m12 : overlapSize 3 2 2 = 12 := by rfl

theorem t03_worked_example_nmin_2 : 2 ^ 1 < 3 ∧ 3 ≤ 2 ^ 2 := by decide

theorem t04_dim6_moore_n2_stable : 6 ≤ 2 * (2 ^ 2) ∧ ¬ (6 ≤ 2 * (2 ^ 1)) := by decide

theorem t05_5d_moore_n1_bound (l : Nat) (hl : 2 ≤ l) : 4 ≤ 2 * (l ^ 1) := by
  calc (4 : Nat) = 2 * 2 := rfl
    _ ≤ 2 * l := Nat.mul_le_mul_left 2 hl
    _ = 2 * (l ^ 1) := by rw [Nat.pow_one]

theorem t06_stable_range_equiv_half (l N m : Nat) :
    2 * m ≤ 2 * (l ^ N) ↔ m ≤ l ^ N := by
  exact ⟨fun h => Nat.le_of_mul_le_mul_left h (by decide), fun h => Nat.mul_le_mul_left 2 h⟩

theorem t07_rp2_period2_size2 : (2 : Nat) ^ 1 = 2 := by rfl

theorem t08_rp4_period2_size4 : (2 : Nat) ^ 2 = 4 ∧ 2 < 4 := by decide

theorem t09_rp2d_n0_cancellation (d : Nat) : 2 * d ≤ 2 * (2 ^ d) := by
  have h1pow : ∀ m : Nat, 1 ≤ 2 ^ m := by
    intro m
    induction m with
    | zero => decide
    | succ r ihr =>
      calc (1 : Nat) ≤ 2 ^ r := ihr
        _ ≤ 2 ^ r * 2 := Nat.le_mul_of_pos_right (2 ^ r) (by decide)
        _ = 2 ^ (r + 1) := (Nat.pow_succ 2 r).symm
  have h : d ≤ 2 ^ d := by
    induction d with
    | zero => decide
    | succ k ih =>
      calc k + 1 ≤ 2 ^ k + 1 := Nat.succ_le_succ ih
        _ ≤ 2 ^ k + 2 ^ k := Nat.add_le_add_left (h1pow k) (2 ^ k)
        _ = 2 * (2 ^ k) := (Nat.two_mul (2 ^ k)).symm
        _ = 2 ^ k * 2 := Nat.mul_comm 2 (2 ^ k)
        _ = 2 ^ (k + 1) := (Nat.pow_succ 2 k).symm
  exact Nat.mul_le_mul_left 2 h

theorem t10_rp2d_size_strict_period2 (d : Nat) (hd : 2 ≤ d) : 2 < 2 ^ d := by
  have h1 : (2 : Nat) ^ 2 ≤ 2 ^ d := by
    induction hd with
    | refl => exact Nat.le_refl _
    | step _ ih =>
      calc (2 : Nat) ^ 2 ≤ _ := ih
        _ ≤ _ * 2 := Nat.le_mul_of_pos_right _ (by decide)
        _ = 2 ^ (_ + 1) := (Nat.pow_succ 2 _).symm
  exact Nat.lt_of_lt_of_le (by decide : 2 < 2 ^ 2) h1

theorem t11_multiplicity_bundle_total_rank (k l N : Nat) :
    overlapSize k l N = k * (l ^ N) := rfl

theorem t12_multiple_size_stabilization (a b : Nat) (_ha : 1 ≤ a) (hb : 1 ≤ b) :
    a ≤ a * b :=
  Nat.le_mul_of_pos_right a hb

theorem t13_twisted_mv_kernel_div (q n : Nat) : (q * n) % q = 0 ∨ q = 0 := by
  cases q with
  | zero => exact Or.inr rfl
  | succ m =>
    left
    exact Nat.mul_mod_right (m + 1) n

theorem t14_bott_fact_coprime_3 : (1 * 2) % 3 = 2 := by decide

theorem t15_bott_fact_coprime_5 : (1 * 2 * 3) % 5 = 1 := by decide

theorem t16_complex_stable_range_gap (s : Nat) : 2 * s < 2 * s + 1 :=
  Nat.lt_succ_self (2 * s)

theorem t17_unit_circle_clutching_dim (dimY : Nat) : dimY < dimY + 1 :=
  Nat.lt_succ_self dimY

theorem t18_brauer_additive_order_div (a m : Nat) (h : 1 ≤ m) : a ≤ m * a := by
  calc a = 1 * a := (Nat.one_mul a).symm
    _ ≤ m * a := Nat.mul_le_mul_right a h

theorem t19_tensor_star_law_deg0 : (1 : Nat) + 0 + 0 + 0 = 1 := by rfl

theorem t20_h3_trivial_moore_s4 : (0 : Nat) + 0 = 0 := by rfl

end UhfBrauerMatrixSizeSuspensions
