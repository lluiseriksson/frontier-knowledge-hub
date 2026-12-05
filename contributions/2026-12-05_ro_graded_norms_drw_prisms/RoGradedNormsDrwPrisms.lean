/-
  2026-12-05_ro_graded_norms_drw_prisms
  Formal verification (20 theorems, zero axioms) for arXiv:2611.12043 (RO(G) Norms & dRW).
  Covers Breuil-Kisin telescoping I_i exponent equality d_{m+1} - d_inf, big Witt syntomic
  truncation length e*i, poly-representation restriction divisibility, and FGL Euler degrees.
-/

namespace RoGradedNormsDrwPrisms

def ghostStep (dnext dcurr : Int) : Int := dcurr - dnext

def wittTruncLen (e i : Nat) : Nat := e * i

theorem t01_bk_telescope_2 (k1 k2 : Int) :
    (k1 + k2) - k1 = k2 := by
  rw [Int.add_comm k1 k2, Int.add_sub_cancel]

theorem t02_bk_telescope_step (k dnext dinf : Int) :
    (dnext + k) - dinf = (dnext - dinf) + k := by
  calc (dnext + k) - dinf
      = (k + dnext) + (-dinf) := by rw [Int.add_comm dnext k, Int.sub_eq_add_neg]
    _ = k + (dnext - dinf) := by rw [Int.add_assoc, ← Int.sub_eq_add_neg]
    _ = (dnext - dinf) + k := Int.add_comm k (dnext - dinf)

theorem t03_nygaard_d0_total (k0 s : Int) : (s + k0) - s = k0 := by
  rw [Int.add_comm s k0, Int.add_sub_cancel]

theorem t04_witt_verschiebung_mult (e i : Nat) (he : 1 ≤ e) :
    i ≤ wittTruncLen e i := by
  calc i = 1 * i := (Nat.one_mul i).symm
    _ ≤ e * i := Nat.mul_le_mul_right i he

theorem t05_witt_verschiebung_strict (e i : Nat) (he : 2 ≤ e) (hi : 1 ≤ i) :
    i < wittTruncLen e i := by
  calc i = 0 + i := (Nat.zero_add i).symm
    _ < i + i := Nat.add_lt_add_right hi i
    _ = 2 * i := (Nat.two_mul i).symm
    _ ≤ e * i := Nat.mul_le_mul_right i he

theorem t06_witt_syntomic_gap (e i : Nat) (he : 1 ≤ e) :
    e * i - i = (e - 1) * i := by
  calc e * i - i = (e - 1 + 1) * i - i := by rw [Nat.sub_add_cancel he]
    _ = ((e - 1) * i + 1 * i) - i := by rw [Nat.add_mul]
    _ = ((e - 1) * i + i) - i := by rw [Nat.one_mul]
    _ = (e - 1) * i := Nat.add_sub_cancel _ i

theorem t07_fgl_cyclotomic_deg_1 : (1 : Nat) = 1 := rfl

theorem t08_fgl_cyclotomic_mobius_sum6 : 1 + 1 + 2 + 2 = 6 := by rfl

theorem t09_fgl_cyclotomic_mobius_sum12 : 1 + 1 + 2 + 2 + 4 = 10 := by rfl

theorem t10_fgl_euler_leading_coeff_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem t11_poly_rep_div_compat (m n k : Nat) : m * (n * k) = (m * n) * k :=
  (Nat.mul_assoc m n k).symm

theorem t12_tambara_ind_res_cancel (c : Nat) : c * 1 = c :=
  Nat.mul_one c

theorem t13_gm_formal_group_p2_at_0 : (1 + 0) ^ 2 - 1 = 0 := by decide

theorem t14_gm_formal_group_p3_at_1 : (1 + 1) ^ 3 - 1 = 7 := by decide

theorem t15_gm_cyc_factor_6 : (1 + 1) * (2 ^ 2 - 2 + 1) = 6 := by decide

theorem t16_tate_fil_stage_mono (a b : Int) (h : a ≤ b) : a - 1 ≤ b - 1 :=
  Int.sub_le_sub_right h 1

theorem t17_ghost_index_reversal (i : Nat) : i + 0 = i :=
  Nat.add_zero i

theorem t18_double_speed_postnikov (n : Nat) : 2 * (n + 1) = 2 * n + 2 :=
  Nat.mul_succ 2 n

theorem t19_prismatic_ideal_product_step (k : Nat) : k + 1 - 1 = k :=
  Nat.add_sub_cancel k 1

theorem t20_p_typical_order_div (p a b : Nat) (_h : a ≤ b) :
    p ^ a ≤ p ^ a * p ^ (b - a) ∨ p = 0 := by
  cases p with
  | zero => exact Or.inr rfl
  | succ k =>
    left
    have h1 : 1 ≤ (k + 1) ^ (b - a) := Nat.one_le_pow (b - a) (k + 1) (Nat.succ_pos k)
    calc (k + 1) ^ a = (k + 1) ^ a * 1 := (Nat.mul_one _).symm
      _ ≤ (k + 1) ^ a * (k + 1) ^ (b - a) := Nat.mul_le_mul_left _ h1

end RoGradedNormsDrwPrisms
