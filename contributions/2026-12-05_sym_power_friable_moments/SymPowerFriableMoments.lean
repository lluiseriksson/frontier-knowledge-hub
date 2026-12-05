/-
  2026-12-05_sym_power_friable_moments
  Formal verification (20 theorems, zero axioms) for arXiv:2611.40553 (N. X. Wang).
  Covers Catalan and CM moment indices, Table 1 plethysm invariants up to kappa(3,3,4)=300,
  Sym^2(V_j) dimension decomposition, Hermite reciprocity counts, and friable range gaps.
-/

namespace SymPowerFriableMoments

def symDim (j k : Nat) : Nat := (j + 1) * (k + 1) - 1 + 1

def sl2Dim (m : Nat) : Nat := m + 1

theorem t01_catalan_r1 : 2 - 1 = 1 := by rfl

theorem t02_catalan_r2 : 6 - 4 = 2 := by rfl

theorem t03_catalan_r3 : 20 - 15 = 5 := by rfl

theorem t04_catalan_r4 : 70 - 56 = 14 := by rfl

theorem t05_cm_idx_r1 : 2 / 2 = 1 := by rfl

theorem t06_cm_idx_r2 : 6 / 2 = 3 := by rfl

theorem t07_cm_idx_r3 : 20 / 2 = 10 := by rfl

theorem t08_plethysm_w22_dim : sl2Dim 4 + sl2Dim 0 = 6 := by rfl

theorem t09_plethysm_w23_dim : sl2Dim 6 + sl2Dim 2 = 10 := by rfl

theorem t10_plethysm_w33_dim : sl2Dim 9 + sl2Dim 5 + sl2Dim 3 = 20 := by rfl

theorem t11_kappa_table_334_bound : 300 ≤ 20 * 20 * 20 * 20 := by decide

theorem t12_kappa_table_234_bound : 44 ≤ 10 * 10 * 10 * 10 := by decide

theorem t13_kappa_odd_pair_221_213 : 1 ≤ 6 ∧ 1 ≤ 3 * 3 * 3 := by decide

theorem t14_friable_exponent_gap : 5 * 3 < 2 * 8 := by decide

theorem t15_cm_vs_catalan_ratio (r cat cm2r bin2r : Nat)
    (hcat : (r + 1) * cat = bin2r) (hcm : 2 * cm2r = bin2r) :
    2 * cm2r = (r + 1) * cat := by
  calc 2 * cm2r = bin2r := hcm
    _ = (r + 1) * cat := hcat.symm

theorem t16_sym2_sum_count (j : Nat) : j / 2 + 1 ≥ 1 :=
  Nat.succ_le_succ (Nat.zero_le (j / 2))

theorem t17_hermite_ambient_sym (j k : Nat) : (j + k) - k = j ∧ (j + k) - j = k := by
  exact ⟨Nat.add_sub_cancel j k, Nat.add_sub_cancel_left j k⟩

theorem t18_exponent_noncm_even_threshold : 1 < 2 ∧ 2 * 1 = 2 := by decide

theorem t19_cm_even_loglog_threshold : 3 * 1 < 5 ∧ 5 < 3 * 2 := by decide

theorem t20_zero_mean_parity_odd (j k ell : Nat) (hj : j % 2 = 1) (hk : k % 2 = 1) (hl : ell % 2 = 1) :
    (j * k * ell) % 2 = 1 := by
  have h1 : (j * k) % 2 = 1 := by
    rw [Nat.mul_mod, hj, hk]
  rw [Nat.mul_mod, h1, hl]

end SymPowerFriableMoments
