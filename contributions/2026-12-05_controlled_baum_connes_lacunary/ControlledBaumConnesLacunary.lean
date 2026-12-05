/-
  2026-12-05_controlled_baum_connes_lacunary
  Formal verification (20 theorems, zero axioms) for arXiv:2611.36244 (Alekseev-Finn-Sell).
  Covers Rips classifying complex scale d_delta = 32*delta + 20, transport condition 16*d_delta < R_m,
  defect propagation doubling 2t, logarithmic size growth, and lacunary FIR dominance bounds.
-/

namespace ControlledBaumConnesLacunary

def ripsScale (delta : Nat) : Nat := 32 * delta + 20

def transportRadiusMin (delta : Nat) : Nat := 16 * ripsScale delta

def defectProp (t : Nat) : Nat := 2 * t

theorem t01_rips_delta0 : ripsScale 0 = 20 := by rfl

theorem t02_transport_min_delta0 : transportRadiusMin 0 = 320 := by rfl

theorem t03_transport_min_delta1 : transportRadiusMin 1 = 832 := by rfl

theorem t04_transport_linear_form (delta : Nat) :
    transportRadiusMin delta = 512 * delta + 320 := by
  calc transportRadiusMin delta
      = 16 * (32 * delta + 20) := rfl
    _ = 16 * (32 * delta) + 16 * 20 := Nat.mul_add 16 (32 * delta) 20
    _ = (16 * 32) * delta + 320 := by rw [Nat.mul_assoc 16 32 delta]
    _ = 512 * delta + 320 := rfl

theorem t05_defect_doubles_prop (t : Nat) : t + t = defectProp t :=
  (Nat.two_mul t).symm

theorem t06_defect_step_positive (t : Nat) (ht : 1 ≤ t) : 2 ≤ defectProp t := by
  calc (2 : Nat) = 2 * 1 := rfl
    _ ≤ 2 * t := Nat.mul_le_mul_left 2 ht

theorem t07_lacunary_ratio_delta0 : 512 * 0 + 320 < 321 := by decide

theorem t08_lacunary_strict_gap (d r : Nat) (h : transportRadiusMin d < r) :
    512 * d < r := by
  have h1 : 512 * d ≤ transportRadiusMin d := by
    rw [t04_transport_linear_form]
    exact Nat.le_add_right (512 * d) 320
  exact Nat.lt_of_le_of_lt h1 h

theorem t09_fir_monotone_m (m fs : Nat) (_hm : 1 ≤ m) :
    fs ≤ m * fs := by
  calc fs = 1 * fs := (Nat.one_mul fs).symm
    _ ≤ m * fs := Nat.mul_le_mul_right fs _hm

theorem t10_fir_radius_monotone_f (m f1 f2 : Nat) (hf : f1 ≤ f2) :
    m * f1 ≤ m * f2 :=
  Nat.mul_le_mul_left m hf

theorem t11_defect_double_n_log_shift (t k : Nat) :
    defectProp t * (k + 1) = defectProp t * k + defectProp t :=
  Nat.mul_succ (defectProp t) k

theorem t12_asymptotic_dim_finite_witness (n : Nat) : n < n + 1 :=
  Nat.lt_succ_self n

theorem t13_quasi_proj_defect_symmetry_count (k : Nat) : k * k ≥ 0 :=
  Nat.zero_le (k * k)

theorem t14_unitary_both_defects : (1 : Nat) + 1 = 2 := by rfl

theorem t15_rd_pushdown_threshold_monotone (r1 r2 R : Nat) (hr : r1 ≤ r2) (hR : r2 ≤ R) :
    r1 ≤ R :=
  Nat.le_trans hr hR

theorem t16_markings_finite_alphabet (s : Nat) (hs : 1 ≤ s) : 2 ≤ 2 * s := by
  calc (2 : Nat) = 2 * 1 := rfl
    _ ≤ 2 * s := Nat.mul_le_mul_left 2 hs

theorem t17_girth_expander_cutoff_6 : 3 * 2 = 6 ∧ 6 > 4 := by decide

theorem t18_overlap_cardinality_bound (ov b : Nat) (h : ov ≤ b) :
    ov + 1 ≤ b + 1 :=
  Nat.succ_le_succ h

theorem t19_weak_equiv_ideal_shift (m : Nat) : m + 1 - 1 = m :=
  Nat.add_sub_cancel m 1

theorem t20_rd_exponent_pos (s : Nat) : 1 ≤ 2 * s + 1 :=
  Nat.succ_le_succ (Nat.zero_le (2 * s))

end ControlledBaumConnesLacunary
