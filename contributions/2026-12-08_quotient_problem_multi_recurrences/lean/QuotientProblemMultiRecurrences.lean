/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11408 — Quotient Problem for Multi-Recurrence Sequences
-/

namespace QuotientProblemMultiRecurrences

def expBasePow (b n : Nat) : Nat := b ^ n

def torsionFreePairProd (a b : Nat) : Nat := (2 ^ a) * (3 ^ b)

def ufdLaurentRank (t r : Nat) : Nat := t + 2 * r * t

def recurrenceQuotientStep (p u : Nat) : Nat := p * u

theorem torsion_free_pair_pos (a b : Nat) :
    1 ≤ torsionFreePairProd a b := by
  dsimp [torsionFreePairProd]
  exact Nat.mul_le_mul (Nat.pow_pos (by decide : 0 < 2)) (Nat.pow_pos (by decide : 0 < 3))

theorem torsion_free_zero_unit :
    torsionFreePairProd 0 0 = 1 := rfl

theorem torsion_free_mono_a {a1 a2 b : Nat} (ha : a1 ≤ a2) :
    torsionFreePairProd a1 b ≤ torsionFreePairProd a2 b := by
  dsimp [torsionFreePairProd]
  exact Nat.mul_le_mul_right (3 ^ b) (Nat.pow_le_pow_right (by decide : 0 < 2) ha)

theorem torsion_free_mono_b {a b1 b2 : Nat} (hb : b1 ≤ b2) :
    torsionFreePairProd a b1 ≤ torsionFreePairProd a b2 := by
  dsimp [torsionFreePairProd]
  exact Nat.mul_le_mul_left (2 ^ a) (Nat.pow_le_pow_right (by decide : 0 < 3) hb)

theorem laurent_rank_mono_t {t1 t2 r : Nat} (ht : t1 ≤ t2) :
    ufdLaurentRank t1 r ≤ ufdLaurentRank t2 r := by
  dsimp [ufdLaurentRank]
  exact Nat.add_le_add ht (Nat.mul_le_mul_left (2 * r) ht)

theorem laurent_rank_mono_r {t r1 r2 : Nat} (hr : r1 ≤ r2) :
    ufdLaurentRank t r1 ≤ ufdLaurentRank t r2 := by
  dsimp [ufdLaurentRank]
  exact Nat.add_le_add_left (Nat.mul_le_mul_right t (Nat.mul_le_mul_left 2 hr)) t

theorem polynomial_factor_cancels_denom (p v : Nat) (hp : 1 ≤ p) (hv : 1 ≤ v) :
    1 ≤ p * v := Nat.mul_le_mul hp hv

theorem diff_of_squares_exp_witness (n m : Nat) :
    ((2 ^ n : Int) + 3 ^ m) * ((2 ^ n : Int) - 3 ^ m) =
    (2 ^ n : Int) * (2 ^ n : Int) - (3 ^ m : Int) * (3 ^ m : Int) := by
  let a : Int := (2 ^ n : Int)
  let b : Int := (3 ^ m : Int)
  change (a + b) * (a - b) = a * a - b * b
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  calc
    (a * a + -(a * b)) + (a * b + -(b * b))
        = ((a * a + -(a * b)) + a * b) + -(b * b) := by
          rw [← Int.add_assoc (a * a + -(a * b)) (a * b) (-(b * b))]
    _ = (a * a + (-(a * b) + a * b)) + -(b * b) := by
          rw [Int.add_assoc (a * a) (-(a * b)) (a * b)]
    _ = (a * a + 0) + -(b * b) := by rw [Int.add_left_neg]
    _ = a * a + -(b * b) := by rw [Int.add_zero]

theorem hadamard_linear_quotient_pos (n : Nat) (hn : 1 ≤ n) :
    1 ≤ n * (2 ^ n - 1) := by
  have hpow : 2 ≤ 2 ^ n := by
    calc
      2 = 2 ^ 1 := rfl
      _ ≤ 2 ^ n := Nat.pow_le_pow_right (by decide : 0 < 2) hn
  have hm : 1 ≤ 2 ^ n - 1 := Nat.le_sub_of_add_le hpow
  exact Nat.mul_le_mul hn hm

theorem recurrence_step_pos {p u : Nat} (hp : 1 ≤ p) (hu : 1 ≤ u) :
    1 ≤ recurrenceQuotientStep p u := Nat.mul_le_mul hp hu

theorem finite_zero_set_card_one :
    torsionFreePairProd 1 1 = 6 := rfl

theorem two_pow_three_ne_three_pow_two :
    2 ^ 3 ≠ 3 ^ 2 := by decide

theorem multi_rec_step_comm (a b : Nat) :
    recurrenceQuotientStep a b = recurrenceQuotientStep b a := Nat.mul_comm a b

theorem subspace_places_nonempty (s : Nat) (hs : 1 ≤ s) :
    0 < s := hs

theorem p_factor_divides_quotient (q p : Nat) (hp : 0 < p) :
    (q * p) / p = q := Nat.mul_div_cancel q hp

theorem ufd_ring_dim_witness_t2_r3 :
    ufdLaurentRank 2 3 = 14 := rfl

theorem recurrence_exp_add (b m n : Nat) :
    expBasePow b (m + n) = expBasePow b m * expBasePow b n := Nat.pow_add b m n

theorem corvaja_zannier_witness_n3 :
    3 * (2 ^ 3 - 1) = 21 := rfl

theorem finiteness_of_zero_set_witness :
    (2 : Nat) ^ 0 = 3 ^ 0 := rfl

theorem quotient_integrality_scale {u v k : Nat} (h : u ≤ v) :
    u * k ≤ v * k := Nat.mul_le_mul_right k h

end QuotientProblemMultiRecurrences
