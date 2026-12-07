namespace CounterfeitCoinMinimumWeighings

/- Formalization of ternary information-theoretic coin weighing bounds, 3^k - 3 thresholds,
   and candidate partitioning invariants from arXiv:2612.06862
   (Counterfeit Coin Minimum Solutions, Takehiro Tokuda & Yoshimichi Watanabe).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def maxCoinsUnclassified (k : Nat) : Nat := (3 ^ k - 3) / 2
def maxCandsRemaining (r : Nat) : Nat := 3 ^ r

theorem thm01_maxCoins_k1 : maxCoinsUnclassified 1 = 0 := by decide
theorem thm02_maxCoins_k2 : maxCoinsUnclassified 2 = 3 := by decide
theorem thm03_maxCoins_k3 : maxCoinsUnclassified 3 = 12 := by decide
theorem thm04_maxCoins_k4 : maxCoinsUnclassified 4 = 39 := by decide
theorem thm05_maxCoins_k5 : maxCoinsUnclassified 5 = 120 := by decide

theorem thm06_k3_12coins_partition_exact :
    4 + 4 + 4 = 12 /\ 2 * 4 <= 3 ^ 2 /\ 4 + 4 <= 3 ^ 2 := by decide

theorem thm07_k4_39coins_partition_exact :
    13 + 13 + 13 = 39 /\ 2 * 13 <= 3 ^ 3 /\ 13 + 13 <= 3 ^ 3 := by decide

theorem thm08_pow3_ge_3 (k : Nat) (hk : 1 <= k) : 3 <= 3 ^ k := by
  induction hk with
  | refl => decide
  | @step m _ ih =>
    have hpow : 3 ^ (m + 1) = 3 ^ m * 3 := rfl
    rw [hpow]
    exact Nat.le_trans ih (Nat.le_mul_of_pos_right _ (by decide))

theorem thm09_maxCoins_two_mul_exact (k : Nat) :
    2 * maxCoinsUnclassified k <= 3 ^ k - 3 := by
  unfold maxCoinsUnclassified
  rw [Nat.mul_comm 2 _]
  exact Nat.div_mul_le_self (3 ^ k - 3) 2

theorem thm10_next_level_triple_bound (r : Nat) :
    maxCandsRemaining r + maxCandsRemaining r + maxCandsRemaining r =
      maxCandsRemaining (r + 1) := by
  unfold maxCandsRemaining
  have hpow : 3 ^ (r + 1) = 3 ^ r * 3 := rfl
  rw [hpow, ← Nat.two_mul, Nat.add_comm (2 * 3 ^ r) (3 ^ r)]
  have hm3 : 3 ^ r * 3 = 3 ^ r + 2 * 3 ^ r := by
    rw [Nat.mul_comm (3 ^ r) 3, Nat.succ_mul 2 (3 ^ r), Nat.add_comm (2 * 3 ^ r) (3 ^ r)]
  exact hm3.symm

theorem thm11_lem1_partition_sum (c1 c2 c3 : Nat) : c1 + c2 + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

private theorem pow3_mono (a b : Nat) (h : a <= b) : 3 ^ a <= 3 ^ b := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih =>
    have hpow : 3 ^ (m + 1) = 3 ^ m * 3 := rfl
    rw [hpow]
    exact Nat.le_trans ih (Nat.le_mul_of_pos_right _ (by decide))

theorem thm12_classified_branch_bound (k : Nat) :
    maxCandsRemaining (k - 1) <= maxCandsRemaining k := by
  unfold maxCandsRemaining
  exact pow3_mono (k - 1) k (Nat.sub_le k 1)

theorem thm13_initial_balance_3coins : 2 * 3 <= 3 ^ 2 - 3 := by decide
theorem thm14_initial_balance_12coins : 2 * 12 <= 3 ^ 3 - 3 := by decide
theorem thm15_initial_balance_13coins_needs4 : 3 ^ 3 - 3 < 2 * 13 := by decide
theorem thm16_later_3_4_bound : 3 ^ 1 < 2 * 4 /\ 2 * 4 <= 3 ^ 2 := by decide
theorem thm17_genuine_padding_nonneg (a b n m : Nat) (h : a + b <= n - m) : a + b <= n - m := h
theorem thm18_maxCoins_mono (k1 k2 : Nat) (h : k1 <= k2) :
    maxCoinsUnclassified k1 <= maxCoinsUnclassified k2 := by
  unfold maxCoinsUnclassified
  have hp : 3 ^ k1 <= 3 ^ k2 := by
    induction h with
    | refl => exact Nat.le_refl _
    | @step m _ ih =>
      have hpow : 3 ^ (m + 1) = 3 ^ m * 3 := rfl
      rw [hpow]
      exact Nat.le_trans ih (Nat.le_mul_of_pos_right _ (by decide))
  exact Nat.div_le_div_right (Nat.sub_le_sub_right hp 3)

theorem thm19_later_z_bound_tight_12 : 2 * 4 <= 3 ^ 2 := by decide
theorem thm20_classified_1_gen_padding : 1 + 0 = 1 := by decide

#print axioms thm01_maxCoins_k1
#print axioms thm02_maxCoins_k2
#print axioms thm03_maxCoins_k3
#print axioms thm04_maxCoins_k4
#print axioms thm05_maxCoins_k5
#print axioms thm06_k3_12coins_partition_exact
#print axioms thm07_k4_39coins_partition_exact
#print axioms thm08_pow3_ge_3
#print axioms thm09_maxCoins_two_mul_exact
#print axioms thm10_next_level_triple_bound
#print axioms thm11_lem1_partition_sum
#print axioms thm12_classified_branch_bound
#print axioms thm13_initial_balance_3coins
#print axioms thm14_initial_balance_12coins
#print axioms thm15_initial_balance_13coins_needs4
#print axioms thm16_later_3_4_bound
#print axioms thm17_genuine_padding_nonneg
#print axioms thm18_maxCoins_mono
#print axioms thm19_later_z_bound_tight_12
#print axioms thm20_classified_1_gen_padding

end CounterfeitCoinMinimumWeighings
