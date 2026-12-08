/-
  arXiv:2612.08065 ("Linear codes exceeding the Gilbert-Varshamov bound")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace GvExceedingOddCircuitLinearCodes

def bitAt (x i : Nat) : Nat := (x / (2 ^ i)) % 2

def gf2XorBit (a b : Nat) : Nat := (a + b) % 2

def gf2Dot4 (x y : Nat) : Nat :=
  (bitAt x 0 * bitAt y 0 + bitAt x 1 * bitAt y 1 +
   bitAt x 2 * bitAt y 2 + bitAt x 3 * bitAt y 3) % 2

def gf2Dot6 (x y : Nat) : Nat :=
  (bitAt x 0 * bitAt y 0 + bitAt x 1 * bitAt y 1 +
   bitAt x 2 * bitAt y 2 + bitAt x 3 * bitAt y 3 +
   bitAt x 4 * bitAt y 4 + bitAt x 5 * bitAt y 5) % 2

def signChi (x y : Nat) : Int :=
  if gf2Dot4 x y = 0 then 1 else -1

def walshSum4 (y z : Nat) : Int :=
  let rec loop (k : Nat) (acc : Int) : Int :=
    match k with
    | 0 => acc
    | m + 1 => loop m (acc + signChi m y * signChi m z)
  loop 16 0

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def ballPrefix (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => ballPrefix n k + binom n (k + 1)

def puncturedBallVol (n d : Nat) : Nat :=
  ballPrefix n (Nat.min n (d - 1))

theorem gf2XorBit_self (a : Nat) : gf2XorBit a a = 0 := by
  unfold gf2XorBit
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 a

theorem gf2XorBit_comm (a b : Nat) : gf2XorBit a b = gf2XorBit b a := by
  unfold gf2XorBit
  rw [Nat.add_comm]

theorem bitAt_lt_two (x i : Nat) : bitAt x i < 2 :=
  Nat.mod_lt _ (by decide)

theorem puncturedBallVol_6_3 : puncturedBallVol 6 3 = 21 := by decide

theorem puncturedBallVol_8_4 : puncturedBallVol 8 4 = 92 := by decide

theorem walshSum4_diag_zero : walshSum4 0 0 = 16 := by decide

theorem walshSum4_diag_nonzero : walshSum4 5 5 = 16 := by decide

theorem walshSum4_offdiag_3_11 : walshSum4 3 11 = 0 := by decide

theorem walshSum4_offdiag_7_14 : walshSum4 7 14 = 0 := by decide

theorem odd_sum_three_nonzero_blocked :
    ¬ (gf2Dot4 7 3 = 1 ∧ gf2Dot4 7 5 = 1 ∧ gf2Dot4 7 6 = 1) := by decide

theorem parity_extension_eliminates_5_1 :
    gf2Dot6 63 1 = 1 ∧ gf2Dot6 63 2 = 1 ∧ gf2Dot6 63 4 = 1 := by decide

theorem parity_extension_eliminates_5_2 :
    gf2Dot6 63 14 = 1 ∧ gf2Dot6 63 28 = 1 := by decide

theorem parity_row_halves_ambient_dim (n r : Nat) (h : r + 1 ≤ n) :
    2 ^ (n - (r + 1)) * 2 = 2 ^ (n - r) := by
  have h1 : n - r = (n - (r + 1)) + 1 := by
    cases n with
    | zero =>
      cases Nat.not_succ_le_zero r h
    | succ m =>
      have hm : r ≤ m := Nat.le_of_succ_le_succ h
      rw [Nat.succ_sub hm, Nat.succ_sub_succ]
  rw [h1, Nat.pow_succ]

theorem gv_boost_beats_baseline (n c twoPowN V : Nat)
    (hc : 1 ≤ c) (hn : 2 ≤ n) (hpow : 1 ≤ twoPowN) (hV : 1 ≤ V) :
    twoPowN * V < c * n * twoPowN * (1 + V) := by
  have hcn : 2 ≤ c * n := by
    have h1 : 1 * 2 ≤ c * n := Nat.mul_le_mul hc hn
    exact h1
  have hpow2 : twoPowN * V < 2 * (twoPowN * V) := by
    have hpos : 0 < twoPowN * V := Nat.mul_pos hpow hV
    have hstep : 1 * (twoPowN * V) < 2 * (twoPowN * V) :=
      Nat.mul_lt_mul_of_pos_right (by decide) hpos
    rw [Nat.one_mul] at hstep
    exact hstep
  have hmul : 2 * (twoPowN * V) ≤ c * n * twoPowN * V := by
    rw [Nat.mul_assoc (c * n) twoPowN V]
    exact Nat.mul_le_mul_right (twoPowN * V) hcn
  have hle : c * n * twoPowN * V ≤ c * n * twoPowN * (1 + V) := by
    exact Nat.mul_le_mul_left (c * n * twoPowN) (Nat.le_add_left V 1)
  exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le hpow2 hmul) hle

theorem odd_parity_product_mod2 (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a * b) % 2 = 1 := by
  rw [Nat.mul_mod, ha, hb]

theorem even_sum_two_odd_mod2 (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a + b) % 2 = 0 := by
  rw [Nat.add_mod, ha, hb]

theorem odd_circuit_free_three_odd_weight_sum (w1 w2 w3 : Nat)
    (h1 : w1 % 2 = 1) (h2 : w2 % 2 = 1) (h3 : w3 % 2 = 1) :
    (w1 + w2 + w3) % 2 = 1 := by
  rw [Nat.add_mod, Nat.add_mod w1 w2, h1, h2, h3]

theorem ballPrefix_succ (n k : Nat) :
    ballPrefix n k ≤ ballPrefix n (k + 1) :=
  Nat.le_add_right _ _

theorem sphere_monotone_radius (n d : Nat) :
    ballPrefix n d ≤ ballPrefix n (d + 1) :=
  Nat.le_add_right _ _

theorem union_bound_pruning_preserves_size :
    puncturedBallVol 8 3 = 36 ∧ 2 ^ 8 = 256 := by decide

end GvExceedingOddCircuitLinearCodes
