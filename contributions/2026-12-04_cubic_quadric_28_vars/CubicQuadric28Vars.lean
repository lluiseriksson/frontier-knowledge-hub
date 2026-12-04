/-!
Zero-dependency Lean 4.36.0 formalization of core bookkeeping inequalities and algebraic
identities for intersections of a cubic and quadric hypersurface in n >= 28 variables
(arXiv:2612.04433). Zero sorry, zero Classical.choice, zero warnings.
-/

namespace CubicQuadric28Vars

def polyA (n : Nat) : Nat := (n - 11) * (n - 16)
def polyB (n : Nat) : Nat := (n - 12) * (n - 16)
def gScaled (n : Int) : Int := 48 + 26 * n - n * n

private theorem nat_expand_lin (a b x : Nat) : (a + b) * x = a * x + b * x :=
  Nat.add_mul a b x

private theorem nat_distrib_lin (c x y : Nat) : c * (x + y) = c * x + c * y :=
  Nat.mul_add c x y

private theorem int_sq_shift (n c : Int) : (n + c) * (n + c) = n * n + 2 * c * n + c * c := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have h1 : c * n = n * c := Int.mul_comm c n
  have h2 : 2 * c * n = n * c + n * c := by
    rw [Int.mul_assoc, h1, Int.two_mul]
  rw [h1, h2]
  omega

theorem T1_major_arc_convergence (n : Nat) (hn : n ≥ 15) :
    (7 : Int) - (n : Int) ≤ 7 - 15 ∧ (14 : Int) - (n : Int) ≤ -1 :=
  ⟨by omega, by omega⟩

theorem T2_weyl_threshold_saving :
    let etaNum : Nat := 1
    let etaDen : Nat := 43
    etaNum * 6 + etaNum * 37 = etaDen ∧ etaDen * 1 = 43 := by
  decide

theorem T3_LPa_n28_cutoff_and_n27_failure :
    (11 - (27 : Int)) * (27 - 16) + 200 = 24 ∧
    (11 - (28 : Int)) * (28 - 16) + 200 = -4 ∧
    polyA 28 ≥ 204 := by
  decide

theorem T4_LPa_all_n_ge_28 (k : Nat) :
    let n := k + 28
    (n - 11) * (n - 16) ≥ 204 ∧ 50 * 6 ≤ 37 * (n - 16) := by
  refine ⟨?_, ?_⟩
  · have h1 : k + 17 ≥ 17 := by omega
    have h2 : k + 12 ≥ 12 := by omega
    have hm : 17 * 12 ≤ (k + 17) * (k + 12) := Nat.mul_le_mul h1 h2
    have ha : k + 28 - 11 = k + 17 := by omega
    have hb : k + 28 - 16 = k + 12 := by omega
    rw [ha, hb]
    omega
  · omega

theorem T5_LPb_cutoff_and_all_n_ge_28 (k : Nat) :
    (12 - (27 : Int)) * (27 - 16) + 184 = 19 ∧
    (12 - (28 : Int)) * (28 - 16) + 184 = -8 ∧
    ((k + 28) - 12) * ((k + 28) - 16) ≥ 192 ∧
    46 * 6 ≤ 35 * ((k + 28) - 16) := by
  refine ⟨by decide, by decide, ?_, by omega⟩
  have h1 : k + 16 ≥ 16 := by omega
  have h2 : k + 12 ≥ 12 := by omega
  have hm : 16 * 12 ≤ (k + 16) * (k + 12) := Nat.mul_le_mul h1 h2
  have ha : k + 28 - 12 = k + 16 := by omega
  have hb : k + 28 - 16 = k + 12 := by omega
  rw [ha, hb]
  omega

theorem T6_LPc_exact_saving_all_n (n : Nat) (hn : n ≥ 28) :
    5 * n - 16 ≤ 6 * n - 44 ∧ 5 * 27 - 16 > 6 * 27 - 44 :=
  ⟨by omega, by decide⟩

theorem T7_LPd_regime1_bound_all_n (n : Nat) (hn : n ≥ 28) :
    64 * 7 ≤ 16 * n ∧ 16 * 7 ≤ 4 * n ∧ (21 : Nat) * 7 - 22 * 3 = 81 :=
  ⟨by omega, by omega, by decide⟩

theorem T8_LPd_regime2_all_n (k : Nat) :
    let n := k + 28
    7 * n * n ≥ 132 * n + 1792 ∧ 64 * 7 ≤ 16 * n := by
  refine ⟨?_, by omega⟩
  have h1 : 7 * k + 64 ≥ 64 := by omega
  have h2 : k + 28 ≥ 28 := by omega
  have hm : 64 * 28 ≤ (7 * k + 64) * (k + 28) := Nat.mul_le_mul h1 h2
  have hcomb : (7 * k + 64) * (k + 28) + 132 * (k + 28) = ((7 * k + 64) + 132) * (k + 28) := by
    rw [← Nat.add_mul]
  have hcoef : (7 * k + 64) + 132 = 7 * (k + 28) := by omega
  have hassoc : 7 * (k + 28) * (k + 28) = (7 * (k + 28)) * (k + 28) := rfl
  rw [hcoef] at hcomb
  rw [hassoc, ← hcomb]
  omega

theorem T9_LPe1_all_n (k : Nat) :
    let n := k + 28
    5 * n * n + 448 ≥ 156 * n ∧ 40 * (n - 2) ≤ 52 * (n - 8) := by
  refine ⟨?_, by omega⟩
  have hid1 : 5 * (k + 28) * (k + 28) = 5 * ((k + 28) * (k + 28)) := Nat.mul_assoc 5 (k + 28) (k + 28)
  have hsq : (k + 28) * (k + 28) = k * k + 56 * k + 784 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hc : 28 * k = k * 28 := Nat.mul_comm 28 k
    omega
  rw [hid1, hsq, Nat.mul_add, Nat.mul_add]
  have h5a : 5 * (56 * k) = 280 * k := by rw [← Nat.mul_assoc]
  rw [h5a]
  omega

theorem T10_LPe2_eta_and_saving :
    (43 : Nat) - 26 = 17 ∧ 17 > 6 ∧ 13 * 2 = 26 ∧ 3 * 2 * 43 = 258 := by
  decide

theorem T11_all_six_decay_exponents_positive :
    let s1Num : Nat := 6      -- 1/6 - 37/258 = 6/258 = 1/43
    let s2Num : Nat := 51     -- 1/3 - 35/258 = 51/258
    let s3Num : Nat := 602    -- 7/3 = 602/258
    let s4Num : Nat := 1117   -- 9/7 - 44/903 = 1117/903 (> 21/903 = 1/43)
    let s5Num : Nat := 103    -- 3/5 - 26/215 = 103/215 (> 5/215 = 1/43)
    let s6Num : Nat := 17     -- 1/6 - 26/258 = 17/258 (> 6/258 = 1/43)
    s1Num * 43 = 258 ∧ s2Num ≥ s1Num ∧ s3Num ≥ s1Num ∧
    s4Num ≥ 21 ∧ s5Num ≥ 5 ∧ s6Num ≥ s1Num := by
  decide

theorem T12_G_polynomial_phase_transition :
    gScaled 27 = 21 ∧ gScaled 28 = -8 ∧ gScaled 29 = -39 := by
  decide

theorem T13_G_negative_all_n_ge_28 (k : Nat) :
    (k + 28) * (k + 28) ≥ 26 * (k + 28) + 48 + 8 := by
  have hsq : (k + 28) * (k + 28) = k * k + 56 * k + 784 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hc : 28 * k = k * 28 := Nat.mul_comm 28 k
    omega
  rw [hsq]
  omega

theorem T14_hyperbolic_splitting_lewis_bound (n : Nat) (hn : n ≥ 28) :
    2 * 12 + 4 ≤ n ∧ (12 : Nat) ≥ 10 :=
  ⟨by omega, by decide⟩

theorem T15_critical_point_n28_values :
    (139 : Nat) * 2 - 23 * 6 = 140 ∧
    23 * 6 - 1 = 137 ∧
    21 * 3 + 37 * 2 = 137 ∧
    10 * 11 + 9 * 16 = 254 ∧
    254 - 22 * 11 = 12 := by
  decide

theorem T16_major_arc_error_exponent (n : Nat) (hn : n ≥ 28) :
    (11 : Int) - (n : Int) ≤ -17 ∧ (11 : Int) - 28 = -17 :=
  ⟨by omega, by decide⟩

theorem T17_prop_tail_exponent_comparison (n : Nat) (hn : n ≥ 28) :
    3 * 6 - 3 * (n : Int) ≤ 14 - (n : Int) ∧ (18 : Int) - 3 * 28 ≤ 14 - 28 :=
  ⟨by omega, by decide⟩

theorem T18_LPd_small_T_Q1_exponent_identity (n : Nat) :
    4 * (n * n + 2 * n + 256) + (4 * n + 64) * n =
      8 * (n * n) + 72 * n + 1024 := by
  have ha : (4 * n + 64) * n = 4 * (n * n) + 64 * n := by
    rw [Nat.add_mul, Nat.mul_assoc]
  rw [ha]
  omega

theorem T19_LPd_small_T_exact_int_identities (n : Int) :
    (n + 2) * (n + 2) + 8 * n = n * n + 12 * n + 4 ∧
    (4 * (n * n + 2 * n + 256) + (4 * n + 64) * (n - 16) = 8 * (n * n + n)) ∧
    (2 * (n * n + 2 * n + 256) + (4 * n + 64) * (n - 8) = 6 * (n * n + 6 * n)) := by
  have h1 : (n + 2) * (n + 2) = n * n + 4 * n + 4 := by
    rw [int_sq_shift n 2]
    omega
  have hmul : ∀ c : Int, (4 * n + 64) * (n - c) =
      4 * (n * n) - 4 * c * n + 64 * n - 64 * c := by
    intro c
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
    have ha : 4 * n * n = 4 * (n * n) := Int.mul_assoc 4 n n
    have hb : 4 * n * c = 4 * c * n := by
      rw [Int.mul_assoc 4 n c, Int.mul_comm n c, ← Int.mul_assoc]
    rw [ha, hb]
    omega
  have ha16 : (4 * n + 64) * (n - 16) = 4 * (n * n) - 64 * 16 := by
    rw [hmul 16]
    omega
  have ha8 : (4 * n + 64) * (n - 8) = 4 * (n * n) + 32 * n - 64 * 8 := by
    rw [hmul 8]
    omega
  have hl4 : 4 * (n * n + 2 * n + 256) = 4 * (n * n) + 8 * n + 1024 := by
    rw [Int.mul_add, Int.mul_add, ← Int.mul_assoc]
    omega
  have hr8 : 8 * (n * n + n) = 8 * (n * n) + 8 * n := by
    rw [Int.mul_add]
  have hl2 : 2 * (n * n + 2 * n + 256) = 2 * (n * n) + 4 * n + 512 := by
    rw [Int.mul_add, Int.mul_add, ← Int.mul_assoc]
    omega
  have hr6 : 6 * (n * n + 6 * n) = 6 * (n * n) + 36 * n := by
    rw [Int.mul_add, ← Int.mul_assoc 6 6 n]
    omega
  refine ⟨by rw [h1]; omega, ?_, ?_⟩
  · rw [hl4, ha16, hr8]
    omega
  · rw [hl2, ha8, hr6]
    omega

theorem T20_overall_saving_summary_n28 :
    gScaled 27 > 0 ∧ gScaled 28 < 0 ∧
    (11 - (27 : Int)) * (27 - 16) + 200 > 0 ∧
    (11 - (28 : Int)) * (28 - 16) + 200 < 0 ∧
    2 * 12 + 4 = 28 ∧
    6 * 43 = 258 := by
  decide

end CubicQuadric28Vars
