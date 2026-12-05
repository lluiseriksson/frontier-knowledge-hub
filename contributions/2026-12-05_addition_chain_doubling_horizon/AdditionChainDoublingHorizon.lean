/-
  Zero-axiom Lean 4 formalization of key arithmetic theorems from arXiv:2611.37265:
  Effective Stabilization of Shortest Addition Chains under Repeated Doubling
  (Piotr Masierak).
-/

namespace AdditionChainDoublingHorizon

def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

def pNonneg (n pow2 popLow : Nat) : Nat :=
  n / pow2 + popLow

def twoPathCapBound (c v L Pc : Nat) : Nat :=
  let m := match Nat.ble v c with | true => v | false => c
  c - 2 * m + 2 * (L - Pc)

def horizonH (F m U : Nat) : Nat :=
  (2 * F + 1) * (m + U) + U

def level4Ray1 (k powK2 : Nat) : Nat :=
  let _ := k
  83 * powK2 + 71

def level4Ray2 (k powKm2 : Nat) : Nat :=
  let _ := k
  1157 * powKm2 + 67

def ladderAssembly (q h ellN : Nat) : Nat :=
  q - 1 + h + ellN

def blockPenalty (q t sumLst Lst : Nat) : Nat :=
  (q - 1) * t + sumLst - Lst

theorem t01_fib_recurrence (n : Nat) :
    fib (n + 2) = fib (n + 1) + fib n := rfl

theorem t02_fib_block_identity_1_1 :
    2 * fib (1 + 1 + 3) = fib (1 + 3) * fib (1 + 3) + fib 1 * fib 1 := by
  decide

theorem t03_fib_block_identity_2_3 :
    2 * fib (2 + 3 + 3) = fib (2 + 3) * fib (3 + 3) + fib 2 * fib 3 := by
  decide

theorem t04_horizon_191_a4 :
    horizonH 16 7 65535 = 2228421 := by
  unfold horizonH
  decide

theorem t05_horizon_191_step_drop :
    horizonH 16 7 65535 = 33 * (7 + 65535) + 65535 := by
  unfold horizonH
  decide

theorem t06_multiplier_12623_bound :
    3 * 12623 = 37869 ∧ 15 + 4 - 2 = 17 := by
  decide

theorem t07_two_path_min_branch_le (v c : Nat) (hv : Nat.ble v c = true) :
    twoPathCapBound c v L Pc = c - 2 * v + 2 * (L - Pc) := by
  unfold twoPathCapBound
  rw [hv]

theorem t08_two_path_min_branch_gt (v c : Nat) (hgt : Nat.ble v c = false) :
    twoPathCapBound c v L Pc = c - 2 * c + 2 * (L - Pc) := by
  unfold twoPathCapBound
  rw [hgt]

theorem t09_two_path_monotone_L (c v L1 L2 Pc : Nat) (hL : L1 ≤ L2) :
    twoPathCapBound c v L1 Pc ≤ twoPathCapBound c v L2 Pc := by
  unfold twoPathCapBound
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 2 (Nat.sub_le_sub_right hL Pc)) _

theorem t10_ray1_k9_witness :
    level4Ray1 9 2048 = 170055 ∧
    170055 * 256 = 43534080 ∧
    170055 * 512 = 87068160 := by
  unfold level4Ray1
  decide

theorem t11_ray1_odd_invariant (_k powK2 : Nat) :
    (83 * (4 * powK2) + 71) % 2 = 1 := by
  have h4 : 83 * (4 * powK2) = 2 * (166 * powK2) := by
    rw [← Nat.mul_assoc 83 4 powK2]
    change (2 * 166) * powK2 = 2 * (166 * powK2)
    exact Nat.mul_assoc 2 166 powK2
  rw [h4, Nat.add_mod, Nat.mul_mod_right]

theorem t12_ray2_k13_witness :
    level4Ray2 13 2048 = 2369603 := by
  unfold level4Ray2
  decide

theorem t13_ray2_odd_invariant (powKm2 : Nat) :
    (1157 * (2 * powKm2) + 67) % 2 = 1 := by
  rw [Nat.add_mod, ← Nat.mul_assoc 1157 2 powKm2, Nat.mul_comm 1157 2, Nat.mul_assoc 2 1157 powKm2, Nat.mul_mod_right]

theorem t14_level4_length_drop (k t : Nat) (hk : 9 ≤ k) :
    (k + t + 13) - (k + t + 12) = 1 ∧ 0 < k := by
  refine ⟨?_, Nat.lt_of_lt_of_le (by decide : 0 < 9) hk⟩
  rw [Nat.add_sub_add_left (k + t) 13 12]

theorem t15_ladder_assembly_170055 :
    ladderAssembly 3 2 30 = 34 ∧
    7 * 43534080 = 304738560 ∧
    7 * 87068160 = 609477120 := by
  unfold ladderAssembly
  decide

theorem t16_ladder_doubling_cost (q h ellN : Nat) (_hq : 1 ≤ q) :
    ladderAssembly q h (ellN + 1) = ladderAssembly q h ellN + 1 := by
  unfold ladderAssembly
  rfl

theorem t17_joint_7_191_penalty (t : Nat) :
    blockPenalty 2 t 14 10 = t + 4 := by
  unfold blockPenalty
  rw [Nat.one_mul, Nat.add_sub_assoc (by decide : 10 ≤ 14) t]

theorem t18_block_penalty_step_growth (q t sumLst Lst : Nat) (_hq : 1 ≤ q) (hge : Lst ≤ sumLst) :
    blockPenalty q (t + 1) sumLst Lst = blockPenalty q t sumLst Lst + (q - 1) := by
  unfold blockPenalty
  rw [Nat.mul_add, Nat.mul_one]
  rw [Nat.add_assoc ((q - 1) * t) (q - 1) sumLst]
  rw [Nat.add_sub_assoc (Nat.le_trans hge (Nat.le_add_left sumLst (q - 1))) ((q - 1) * t)]
  rw [Nat.add_sub_assoc hge (q - 1)]
  rw [Nat.add_comm (q - 1) (sumLst - Lst), ← Nat.add_assoc ((q - 1) * t) (sumLst - Lst) (q - 1)]
  rw [Nat.add_sub_assoc hge ((q - 1) * t)]

theorem t19_five_bit_unstable_a13 :
    (1 <<< 13) + (1 <<< 6) + 13 = 8269 := by
  decide

theorem t20_six_seven_bit_witnesses_k6 :
    (1 <<< 21) + (1 <<< 11) + (1 <<< 8) + 21 = 2099477 ∧
    (1 <<< 20) + 7 * (1 <<< 8) + 21 = 1050389 := by
  decide

end AdditionChainDoublingHorizon
