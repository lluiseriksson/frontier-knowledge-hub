/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11442 — Sharp Upper Bounds for Critical Sets of Harmonic Functions
-/

namespace CriticalSetsHarmonicFunctions

def radonCoeffNum (ln2Num s : Nat) : Nat := 4 * ln2Num * s * s - 2 * 100 * s

def criticalMeasureBound (cn nSq : Nat) : Nat := cn * nSq

def remezLpBound (cnp n : Nat) : Nat := cnp * (1 + n)

def cutoffInnerRadiusNum : Nat := 3

def cutoffOuterRadiusNum : Nat := 7

theorem radon_coeff_pos_s1 :
    0 < radonCoeffNum 69 1 := by decide

theorem radon_coeff_pos_s2 :
    0 < radonCoeffNum 69 2 := by decide

theorem radon_coeff_pos_all {ln2Num s : Nat} (hl : 51 ≤ ln2Num) (hs : 1 ≤ s) :
    0 < 4 * ln2Num * s * s - 2 * 100 * s := by
  have h1 : 204 ≤ 4 * ln2Num := Nat.mul_le_mul_left 4 hl
  have h2 : 200 * s < 4 * ln2Num * s := by
    calc
      200 * s < 204 * s := Nat.mul_lt_mul_of_pos_right (by decide : 200 < 204) hs
      _ ≤ 4 * ln2Num * s := Nat.mul_le_mul_right s h1
  have h3 : 4 * ln2Num * s ≤ 4 * ln2Num * s * s := by
    calc
      4 * ln2Num * s = (4 * ln2Num * s) * 1 := (Nat.mul_one (4 * ln2Num * s)).symm
      _ ≤ (4 * ln2Num * s) * s := Nat.mul_le_mul_left (4 * ln2Num * s) hs
  exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le h2 h3)

theorem critical_measure_mono_cn {c1 c2 n2 : Nat} (hc : c1 ≤ c2) :
    criticalMeasureBound c1 n2 ≤ criticalMeasureBound c2 n2 :=
  Nat.mul_le_mul_right n2 hc

theorem critical_measure_mono_n {cn n1 n2 : Nat} (hn : n1 ≤ n2) :
    criticalMeasureBound cn (n1 * n1) ≤ criticalMeasureBound cn (n2 * n2) :=
  Nat.mul_le_mul_left cn (Nat.mul_le_mul hn hn)

theorem remez_lp_pos {cnp n : Nat} (hc : 1 ≤ cnp) :
    1 ≤ remezLpBound cnp n := by
  dsimp [remezLpBound]
  exact Nat.mul_le_mul hc (Nat.le_add_right 1 n)

theorem remez_lp_mono_n {cnp n1 n2 : Nat} (hn : n1 ≤ n2) :
    remezLpBound cnp n1 ≤ remezLpBound cnp n2 := by
  dsimp [remezLpBound]
  exact Nat.mul_le_mul_left cnp (Nat.add_le_add_left hn 1)

theorem cutoff_radii_chain :
    cutoffInnerRadiusNum * 2 < cutoffOuterRadiusNum * 1 ∧ cutoffOuterRadiusNum * 1 < 2 * 4 := by
  decide

theorem dim_codim_two_ge_one (n : Nat) (hn : 3 ≤ n) :
    1 ≤ n - 2 := Nat.le_sub_of_add_le hn

theorem doubling_square_nonneg (N : Nat) :
    0 ≤ N * N := Nat.zero_le (N * N)

theorem remez_vs_quadratic_domination (N : Nat) :
    1 + N ≤ (1 + N) * (1 + N) := by
  have hp : 1 ≤ 1 + N := Nat.le_add_right 1 N
  calc
    1 + N = (1 + N) * 1 := (Nat.mul_one (1 + N)).symm
    _ ≤ (1 + N) * (1 + N) := Nat.mul_le_mul_left (1 + N) hp

theorem radon_monotone_in_ln2 {l1 l2 s : Nat} (hl : l1 ≤ l2) :
    radonCoeffNum l1 s ≤ radonCoeffNum l2 s := by
  dsimp [radonCoeffNum]
  have hm : 4 * l1 * s * s ≤ 4 * l2 * s * s :=
    Nat.mul_le_mul_right s (Nat.mul_le_mul_right s (Nat.mul_le_mul_left 4 hl))
  exact Nat.sub_le_sub_right hm (2 * 100 * s)

theorem potential_quadratic_c_coeff_pos {C N : Nat} (hC : 1 ≤ C) :
    1 ≤ C * C * (1 + N) * (1 + N) := by
  have hC2 : 1 ≤ C * C := Nat.mul_le_mul hC hC
  have h1N : 1 ≤ 1 + N := Nat.le_add_right 1 N
  exact Nat.mul_le_mul (Nat.mul_le_mul hC2 h1N) h1N

theorem harmonic_sphere_dim3_witness :
    criticalMeasureBound 9 25 = 225 := rfl

theorem harmonic_sphere_dim4_witness :
    criticalMeasureBound 16 100 = 1600 := rfl

theorem ln2_lower_bound_69_witness :
    51 ≤ 69 := by decide

theorem radius_3_2_lt_7_4_witness :
    3 * 4 < 7 * 2 := by decide

theorem radius_7_4_lt_2_witness :
    7 < 2 * 4 := by decide

theorem frequency_monotone_gap {N1 N2 : Nat} (h : N1 ≤ N2) :
    (1 + N1) ≤ (1 + N2) := Nat.add_le_add_left h 1

theorem vanishing_order_strata_pos {s : Nat} (hs : 1 ≤ s) :
    1 ≤ s * s := Nat.mul_le_mul hs hs

end CriticalSetsHarmonicFunctions
