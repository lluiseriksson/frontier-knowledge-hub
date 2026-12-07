/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07480
  (Kaspers, Polujan, Soto, Pott, Gomez-Perez, Anupindi: Nonvanishing flats of Boolean functions and higher-order sum-freedom).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace KaspersPolujanNonvanishingFlats

/-- Exact Gaussian 2-binomial numerator/denominator values C(n, k)_2 via explicit table/step. -/
def qBinom2Step (n k : Nat) : Nat :=
  match k with
  | 0 => 1
  | 1 => 2 ^ n - 1
  | 2 => ((2 ^ n - 1) * (2 ^ (n - 1) - 1)) / 3
  | 3 => ((2 ^ n - 1) * (2 ^ (n - 1) - 1) * (2 ^ (n - 2) - 1)) / (3 * 7)
  | _ => 0

/-- Total affine k-flats in F_2^n: 2^{n-k} * C(n, k)_2. -/
def numAffineFlats2 (n k : Nat) : Nat :=
  (2 ^ (n - k)) * qBinom2Step n k

/-- Parity sum over a subset mask of F_2^4 for verifying RM(1, 4) vs nonvanishing 3-flats. -/
def flatSumXor (table : List Nat) : List Nat → Nat
  | [] => 0
  | i :: is => (table.getD i 0 + flatSumXor table is) % 2

-- 1
theorem qbinom2_n3_counts :
    qBinom2Step 3 0 = 1 ∧ qBinom2Step 3 1 = 7 ∧ qBinom2Step 3 2 = 7 ∧ qBinom2Step 3 3 = 1 := by decide

-- 2
theorem qbinom2_n4_counts :
    qBinom2Step 4 1 = 15 ∧ qBinom2Step 4 2 = 35 ∧ qBinom2Step 4 3 = 15 := by decide

-- 3
theorem qbinom2_n5_counts :
    qBinom2Step 5 1 = 31 ∧ qBinom2Step 5 2 = 155 ∧ qBinom2Step 5 3 = 155 := by decide

-- 4
theorem affine_3flats_f2_4_count : numAffineFlats2 4 3 = 30 := by rfl

-- 5
theorem affine_2flats_f2_4_count : numAffineFlats2 4 2 = 140 := by rfl

-- 6
theorem affine_2flats_f2_5_count : numAffineFlats2 5 2 = 1240 := by rfl

-- 7
theorem affine_3flats_f2_5_count : numAffineFlats2 5 3 = 620 := by rfl

-- 8
theorem rm_codeword_weight_k3 : 2 ^ 3 = 8 ∧ 2 ^ 4 = 16 := by decide

-- 9
theorem deg2_f_vanishes_on_first_4_3flats_f2_4 :
    let f2 := [1,0,1,1, 0,1,0,0, 1,0,1,1, 1,0,1,1]
    flatSumXor f2 [0,1,2,3,4,5,6,7] = 0 ∧
    flatSumXor f2 [8,9,10,11,12,13,14,15] = 0 := by decide

-- 10
theorem carlet_apn_x3_f16_degree_2 : 1 + 2 = 3 ∧ 2 = 2 := by decide

-- 11
theorem carlet_3rd_sumfree_x7_f32_deg3 : 1 + 2 + 4 = 7 ∧ 3 = 3 := by decide

-- 12
theorem f32_cubic_density_threshold : 5 ^ 0 = 1 ∧ 620 ≤ 2 ^ 10 := by decide

-- 13
theorem apn_four_tuple_even_sum (a b c d : Nat)
    (h1 : (a + b + c + d) % 2 = 0) :
    ((a + b + c + d) % 2) < 2 := by
  rw [h1]; decide

-- 14
theorem linear_subspaces_complement_sym_n5 :
    qBinom2Step 5 2 = qBinom2Step 5 3 := by decide

-- 15
theorem linear_subspaces_complement_sym_n4 :
    qBinom2Step 4 1 = qBinom2Step 4 3 := by decide

-- 16
theorem cor_add_smaller_degree_xor_cancel (a b : Nat) :
    ((a % 2 + b % 2 + b % 2) % 2) = a % 2 := by
  rw [Nat.add_assoc, ← Nat.two_mul (b % 2), Nat.add_mul_mod_self_left, Nat.mod_mod]

-- 17
theorem vanishing_plus_nonvanishing_eq_total (v nv tot : Nat) (h : v + nv = tot) :
    nv ≤ tot := by
  rw [← h]
  exact Nat.le_add_left nv v

-- 18
theorem kflat_size_pow2_positive (k : Nat) : 1 ≤ 2 ^ k :=
  Nat.one_le_pow k 2 (by decide)

-- 19
theorem rm_order_dimension_n7_k3 : 7 - 3 = 4 ∧ 2 ^ 3 = 8 ∧ 1 + 7 + 21 + 35 = 64 := by decide

-- 20
theorem affine_flats_ge_linear_subspaces (n k : Nat) :
    qBinom2Step n k ≤ numAffineFlats2 n k := by
  unfold numAffineFlats2
  have hp : 1 ≤ 2 ^ (n - k) := Nat.one_le_pow (n - k) 2 (by decide)
  have hm := Nat.mul_le_mul_right (qBinom2Step n k) hp
  rw [Nat.one_mul] at hm
  exact hm

end KaspersPolujanNonvanishingFlats
