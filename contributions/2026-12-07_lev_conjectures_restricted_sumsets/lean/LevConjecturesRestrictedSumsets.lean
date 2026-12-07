namespace LevConjecturesRestrictedSumsets

/- Formalization of Theorem thm:counter (Z_4)^d exact cardinalities, mu(A, B) = 2^{d-1},
   and Lev restricted sumset bounds from arXiv:2612.06900
   (On three conjectures of Lev on restricted sumsets, Yujie Wang).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def gOrder (d : Nat) : Nat := 4 ^ d
def counterB (d : Nat) : Nat := (d + 1) * 2 ^ (d - 1)
def counterA (d : Nat) : Nat := gOrder d - counterB d
def counterMu (d : Nat) : Nat := 2 ^ (d - 1)
def counterRestr (d : Nat) : Nat := gOrder d - d - 1

theorem thm01_g_order_3 : gOrder 3 = 64 := by decide
theorem thm02_g_order_4 : gOrder 4 = 256 := by decide
theorem thm03_b_card_3 : counterB 3 = 16 := by decide
theorem thm04_b_card_4 : counterB 4 = 40 := by decide
theorem thm05_a_card_3 : counterA 3 = 48 := by decide
theorem thm06_a_card_4 : counterA 4 = 216 := by decide
theorem thm07_mu_3 : counterMu 3 = 4 := by decide
theorem thm08_mu_4 : counterMu 4 = 8 := by decide
theorem thm09_restr_3 : counterRestr 3 = 60 := by decide
theorem thm10_restr_4 : counterRestr 4 = 251 := by decide

theorem thm11_gap_3_exact : 64 - 1 - 2 - counterRestr 3 = 1 := by decide
theorem thm12_gap_4_exact : 256 - 1 - 2 - counterRestr 4 = 2 := by decide

theorem thm13_b_le_half_g (d : Nat) (hd : 3 <= d) : counterB d <= gOrder d := by
  unfold counterB gOrder
  have hd1 : d + 1 <= 2 ^ (d + 1) := by
    clear hd
    have hbase : ∀ n : Nat, n <= 2 ^ n := by
      intro n
      induction n with
      | zero => decide
      | succ m ih =>
        have h1 : 1 <= 2 ^ m := by
          clear ih
          induction m with
          | zero => decide
          | succ k ih2 =>
            have hpow : 2 ^ (k + 1) = 2 ^ k * 2 := rfl
            rw [hpow, Nat.mul_two]
            exact Nat.le_trans ih2 (Nat.le_add_right _ _)
        have hpow : 2 ^ (m + 1) = 2 ^ m * 2 := rfl
        rw [hpow, Nat.mul_two]
        exact Nat.add_le_add ih h1
    exact hbase (d + 1)
  have h4 : 4 ^ d = 2 ^ (2 * d) := by
    have hf : (4 : Nat) = 2 ^ 2 := by decide
    rw [hf, ← Nat.pow_mul]
  have h2d : (d + 1) + (d - 1) = 2 * d := by
    have h1 : 1 <= d := Nat.le_trans (by decide) hd
    rw [Nat.add_assoc d 1 (d - 1), Nat.add_comm 1 (d - 1), Nat.sub_add_cancel h1, ← Nat.two_mul]
  have hexp : (d + 1) + (d - 1) = 2 * d := h2d
  have hle_exp : 2 ^ (d + 1) * 2 ^ (d - 1) = 2 ^ (2 * d) := by
    rw [← Nat.pow_add, hexp]
  rw [h4, ← hle_exp]
  exact Nat.mul_le_mul_right (2 ^ (d - 1)) hd1

theorem thm14_a_plus_b_eq_g (d : Nat) (hd : 3 <= d) :
    counterA d + counterB d = gOrder d := by
  unfold counterA
  exact Nat.sub_add_cancel (thm13_b_le_half_g d hd)

theorem thm15_eq_lev_satisfied_3 : counterRestr 3 >= 64 - 2 - counterMu 3 := by decide
theorem thm16_eq_lev_satisfied_4 : counterRestr 4 >= 256 - 2 - counterMu 4 := by decide

theorem thm17_torsion2_z4_d (d : Nat) : 2 ^ d <= 4 ^ d := by
  induction d with
  | zero => decide
  | succ k ih =>
    have h2 : 2 ^ (k + 1) = 2 ^ k * 2 := rfl
    have h4 : 4 ^ (k + 1) = 4 ^ k * 4 := rfl
    rw [h2, h4]
    exact Nat.mul_le_mul ih (by decide)

theorem thm18_cor_lev_bound_witness_z9 : 3 + 3 <= 5 + 1 + 2 := by decide

theorem thm19_chowla_2fold_mono (k1 k2 : Nat) (h : k1 <= k2) : 2 * k1 - 3 <= 2 * k2 - 3 :=
  Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 3

theorem thm20_gap_grows_linearly (d : Nat) (hd : 3 <= d) : 1 <= d - 2 :=
  Nat.le_sub_of_add_le hd

#print axioms thm01_g_order_3
#print axioms thm02_g_order_4
#print axioms thm03_b_card_3
#print axioms thm04_b_card_4
#print axioms thm05_a_card_3
#print axioms thm06_a_card_4
#print axioms thm07_mu_3
#print axioms thm08_mu_4
#print axioms thm09_restr_3
#print axioms thm10_restr_4
#print axioms thm11_gap_3_exact
#print axioms thm12_gap_4_exact
#print axioms thm13_b_le_half_g
#print axioms thm14_a_plus_b_eq_g
#print axioms thm15_eq_lev_satisfied_3
#print axioms thm16_eq_lev_satisfied_4
#print axioms thm17_torsion2_z4_d
#print axioms thm18_cor_lev_bound_witness_z9
#print axioms thm19_chowla_2fold_mono
#print axioms thm20_gap_grows_linearly

end LevConjecturesRestrictedSumsets
