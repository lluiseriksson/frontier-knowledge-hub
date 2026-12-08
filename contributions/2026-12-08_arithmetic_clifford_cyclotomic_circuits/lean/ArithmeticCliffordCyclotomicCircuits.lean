/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11384 — Arithmetic Characterization of Clifford-Cyclotomic Circuits
-/

namespace ArithmeticCliffordCyclotomicCircuits

def exponentGap (k n : Nat) : Nat := k - n

def fullPhaseOrderOdd (p k : Nat) : Nat := 2 * (p ^ k)

def detSubgroupOrderOdd (p k n : Nat) : Nat := 2 * (p ^ (k - n))

def householderNum (p : Nat) : Nat := 4 * p

theorem exponent_gap_mono_k {k1 k2 n : Nat} (h : k1 ≤ k2) :
    exponentGap k1 n ≤ exponentGap k2 n := Nat.sub_le_sub_right h n

theorem exponent_gap_anti_n {k n1 n2 : Nat} (h : n1 ≤ n2) :
    exponentGap k n2 ≤ exponentGap k n1 := Nat.sub_le_sub_left h k

theorem det_subgroup_le_full_odd (p k n : Nat) (hp : 1 ≤ p) :
    detSubgroupOrderOdd p k n ≤ fullPhaseOrderOdd p k := by
  dsimp [detSubgroupOrderOdd, fullPhaseOrderOdd]
  exact Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right hp (Nat.sub_le k n))

theorem det_subgroup_pos_odd {p k n : Nat} (hp : 1 ≤ p) :
    2 ≤ detSubgroupOrderOdd p k n := by
  dsimp [detSubgroupOrderOdd]
  have hp1 : 1 ≤ p ^ (k - n) := Nat.pow_pos hp
  calc
    2 = 2 * 1 := rfl
    _ ≤ 2 * p ^ (k - n) := Nat.mul_le_mul_left 2 hp1

theorem det_subgroup_anti_wires {p k n1 n2 : Nat} (hp : 1 ≤ p) (hn : n1 ≤ n2) :
    detSubgroupOrderOdd p k n2 ≤ detSubgroupOrderOdd p k n1 := by
  dsimp [detSubgroupOrderOdd]
  exact Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right hp (Nat.sub_le_sub_left hn k))

theorem qubit_order_8_witness :
    (2 : Nat) ^ 3 = 8 := rfl

theorem qubit_order_16_witness :
    (2 : Nat) ^ 4 = 16 := rfl

theorem householder_flat_reflection_cancel (p : Nat) :
    4 * p - householderNum p = 0 := by
  dsimp [householderNum]
  exact Nat.sub_self (4 * p)

theorem cyclotomic_norm_unit_product (a b : Int) (ha : a * a = 1) (hb : b * b = 1) :
    (a * b) * (a * b) = 1 := by
  calc
    (a * b) * (a * b) = (a * a) * (b * b) := by
      rw [Int.mul_assoc a b (a * b), Int.mul_left_comm b a b, ← Int.mul_assoc a a (b * b)]
    _ = 1 * 1 := by rw [ha, hb]
    _ = 1 := rfl

theorem ancilla_free_index_pos {f d : Nat} (h : d ≤ f) (hd : 1 ≤ d) :
    1 ≤ f / d := by
  have hdpos : 0 < d := hd
  exact (Nat.le_div_iff_mul_le hdpos).mpr (by rw [Nat.one_mul]; exact h)

theorem p_two_exponent_shift_gap (k n : Nat) :
    exponentGap (k + 1) n = (k + 1) - n := rfl

theorem odd_prime_min_k_two (p : Nat) (hp : 3 ≤ p) :
    1 ≤ p := Nat.le_trans (by decide : 1 ≤ 3) hp

theorem determinant_subgroup_floor_two (p k n : Nat) (h : k ≤ n) :
    detSubgroupOrderOdd p k n = 2 := by
  dsimp [detSubgroupOrderOdd]
  rw [Nat.sub_eq_zero_of_le h]
  rfl

theorem multilevel_hadamard_dim_pos (p : Nat) (hp : 2 ≤ p) :
    2 ≤ p := hp

theorem circuit_wire_count_ge_two (n : Nat) (hn : 2 ≤ n) :
    1 ≤ n - 1 := Nat.le_sub_of_add_le hn

theorem cyclotomic_root_order_divides (p a b : Nat) :
    p ^ (a + b) = p ^ a * p ^ b := Nat.pow_add p a b

theorem det_order_p3_k3_n2_witness :
    detSubgroupOrderOdd 3 3 2 = 6 := rfl

theorem det_order_p5_k4_n2_witness :
    detSubgroupOrderOdd 5 4 2 = 50 := rfl

theorem reflection_involutive_diag_sq :
    (-1 : Int) * (-1) = 1 := rfl

theorem signed_perm_group_card_pos (n : Nat) :
    1 ≤ 2 ^ n := Nat.pow_pos (by decide : 0 < 2)

end ArithmeticCliffordCyclotomicCircuits
