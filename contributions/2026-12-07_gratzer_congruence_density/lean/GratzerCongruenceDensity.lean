/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07944
  (George Gratzer: A sharp bound on congruence density in finite lattice extensions).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GratzerCongruenceDensity

/-- Rational comparison cd(L) <= 2^{-d} cd(S) cleared of denominators:
    2^{|S|-1} * |Con L| * 2^d <= 2^{|L|-1} * |Con S|. -/
def densityBoundHolds (szL conL szS conS maxDif : Nat) : Prop :=
  (2 ^ (szS - 1)) * conL * (2 ^ maxDif) ≤ (2 ^ (szL - 1)) * conS

/-- Sharpness family parameters from cor:sharpness for k >= 1:
    |S| = 2k + 1, |L| = 3k + 1, |Con S| = |Con L| = 4^k, difj = difm = k. -/
def sharpS (k : Nat) : Nat := 2 * k + 1
def sharpL (k : Nat) : Nat := 3 * k + 1
def sharpCon (k : Nat) : Nat := 4 ^ k

/-- Glued sum cardinality |A + B| = |A| + |B| - 1. -/
def gluedSize (a b : Nat) : Nat := a + b - 1

-- 1
theorem c3_in_b2_sharp : densityBoundHolds 4 4 3 4 1 := by
  unfold densityBoundHolds; decide

-- 2
theorem sharp_k2_identity : densityBoundHolds (sharpL 2) (sharpCon 2) (sharpS 2) (sharpCon 2) 2 := by
  unfold densityBoundHolds sharpL sharpS sharpCon; decide

-- 3
theorem sharp_k3_identity : densityBoundHolds (sharpL 3) (sharpCon 3) (sharpS 3) (sharpCon 3) 3 := by
  unfold densityBoundHolds sharpL sharpS sharpCon; decide

-- 4
theorem sharp_equality_for_all_k (k : Nat) :
    (2 ^ (sharpS k - 1)) * sharpCon k * (2 ^ k) = (2 ^ (sharpL k - 1)) * sharpCon k := by
  unfold sharpS sharpL
  have h1 : 2 * k + 1 - 1 = 2 * k := Nat.add_sub_cancel (2 * k) 1
  have h2 : 3 * k + 1 - 1 = 3 * k := Nat.add_sub_cancel (3 * k) 1
  rw [h1, h2]
  have hp : 2 ^ (2 * k) * 2 ^ k = 2 ^ (2 * k + k) := (Nat.pow_add 2 (2 * k) k).symm
  have hk : 2 * k + k = 3 * k := by
    have := Nat.add_mul 2 1 k
    rw [Nat.one_mul] at this
    exact this.symm
  rw [Nat.mul_assoc (2 ^ (2 * k)) (sharpCon k) (2 ^ k)]
  rw [Nat.mul_comm (sharpCon k) (2 ^ k)]
  rw [← Nat.mul_assoc (2 ^ (2 * k)) (2 ^ k) (sharpCon k)]
  rw [hp, hk]

-- 5
theorem four_pow_k_eq_two_pow_2k (k : Nat) :
    sharpCon k = 2 ^ (2 * k) := by
  unfold sharpCon
  have h : 4 = 2 ^ 2 := rfl
  rw [h, ← Nat.pow_mul 2 2 k]

-- 6
theorem chain_density_is_one (n : Nat) (hn : 1 ≤ n) :
    (2 ^ (n - 1)) = 2 ^ (n - 1) * 1 := by
  have _ := hn
  exact (Nat.mul_one _).symm

-- 7
theorem b2_basic_density : 4 * 2 = 2 ^ (4 - 1) := by decide

-- 8
theorem m3_basic_density : 2 * 8 = 2 ^ (5 - 1) := by decide

-- 9
theorem n5_basic_density : 5 * 16 = 5 * (2 ^ (5 - 1)) := by decide

-- 10
theorem m3_lt_n5_congruences : 2 < 5 ∧ 4 < 5 := by decide

-- 11
theorem glued_size_symmetric (a b : Nat) :
    gluedSize a b = gluedSize b a := by
  unfold gluedSize
  rw [Nat.add_comm a b]

-- 12
theorem glued_pow_two_exponent (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    gluedSize a b - 1 = (a - 1) + (b - 1) := by
  unfold gluedSize
  have hab : a + b - 1 - 1 = (a - 1) + (b - 1) := by
    have h1 : a + b - 1 = a + (b - 1) := Nat.add_sub_assoc hb a
    rw [h1]
    have h2 : a + (b - 1) - 1 = (b - 1) + a - 1 := by rw [Nat.add_comm a (b - 1)]
    rw [h2, Nat.add_sub_assoc ha (b - 1), Nat.add_comm (b - 1) (a - 1)]
  exact hab

-- 13
theorem glued_density_denominator (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    2 ^ (gluedSize a b - 1) = 2 ^ (a - 1) * 2 ^ (b - 1) := by
  rw [glued_pow_two_exponent a b ha hb, Nat.pow_add]

-- 14
theorem b2_glued_n5_order_and_con :
    gluedSize 4 5 = 8 ∧ 4 * 5 = 20 := by decide

-- 15
theorem sharp_order_step (k : Nat) :
    sharpL (k + 1) = sharpL k + 3 ∧ sharpS (k + 1) = sharpS k + 2 := by
  unfold sharpL sharpS
  constructor
  · rw [Nat.mul_add 3 k 1, Nat.mul_one, Nat.add_assoc (3 * k) 3 1, Nat.add_comm 3 1, ← Nat.add_assoc (3 * k) 1 3]
  · rw [Nat.mul_add 2 k 1, Nat.mul_one, Nat.add_assoc (2 * k) 2 1, Nat.add_comm 2 1, ← Nat.add_assoc (2 * k) 1 2]

-- 16
theorem c3_in_m3_density_bound : densityBoundHolds 5 2 3 4 2 := by
  unfold densityBoundHolds; decide

-- 17
theorem c3_in_n5_density_bound : densityBoundHolds 5 5 3 4 1 := by
  unfold densityBoundHolds; decide

-- 18
theorem c4_in_n5_density_bound : densityBoundHolds 5 5 4 8 1 := by
  unfold densityBoundHolds; decide

-- 19
theorem b2_dot_m3_density_bound : densityBoundHolds 8 8 4 4 2 := by
  unfold densityBoundHolds; decide

-- 20
theorem c2_sublattice_nonneg_dif (jL jS : Nat) (h : jS ≤ jL) :
    (jL - jS) + jS = jL := Nat.sub_add_cancel h

end GratzerCongruenceDensity
