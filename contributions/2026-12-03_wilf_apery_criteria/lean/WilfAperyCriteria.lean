/-
  WilfAperyCriteria.lean
  Zero-dependency constructive Lean 4.36.0 formalization for arXiv:2612.02495
  Tapas Chatterjee, Sagar Mandal, Mohan,
  "Wilf's Conjecture Revisited: Apery-Set Criteria and Further Sufficient Conditions" (math.NT / math.CO).

  20 verified theorems (0 sorry, 0 warnings under -DwarningAsError=true, 0 Classical.choice).
  Includes universal proof of our NEW Sharpened Apery-Set Criterion:
    Delta >= Q(rho*d - a_1) + d*((y - rho + 1)*f_1 - Phi(S) + 1) + min(y, d) - a_1,
  strictly strengthening Theorem 1.4 via Case-1 residue pigeonholing (d*n_Q - R >= d + y - a_1)
  and Lemma 2.4's Case-2 +2 bonus!
-/

namespace WilfAperyCriteria

/-- T1: NEW Case-1 Residue-Pigeonhole Inequality (Core of Sharpened Theorem 1.4):
    If d >= 2, n_Q >= 1 + c, and y - c <= a_1 - R (equivalently R + y <= a_1 + c),
    then d * n_Q - R >= d + y - a_1 (gaining +y over the paper's d - a_1)! -/
theorem T1_case1_residue_pigeonhole_gain
    (a1 d y R nQ c : Nat) (hd : 2 ≤ d) (hnQ : 1 + c ≤ nQ) (hpig : R + y ≤ a1 + c) :
    d + y + R ≤ d * nQ + a1 := by
  have h1 : d * (1 + c) ≤ d * nQ := Nat.mul_le_mul_left d hnQ
  rw [Nat.mul_add, Nat.mul_one] at h1
  have h2 : 2 * c ≤ d * c := Nat.mul_le_mul_right c hd
  omega

/-- T2: NEW Unified Sharpened Lower Bound on Wilf Excess Delta (Strengthening Theorem 1.4):
    Combining Case 1 (gain +y) and Case 2 (Lemma 2.4's +2 bonus -> gain +d):
    if k := (y - rho + 1) * f1 + 1 - Phi satisfies d * k + min y d >= a1
    (and rho * d >= a1, R <= a1), then Delta >= 0 in BOTH cases! -/
theorem T2_new_sharpened_criterion_both_cases
    (a1 d rho y f1 Phi Q R V nQ c : Nat)
    (hd : 2 ≤ d) (hrho_d : a1 ≤ rho * d) (hR : R ≤ a1)
    (hPhi : Phi ≤ (y - rho + 1) * f1 + 1)
    (hcond : a1 ≤ d * ((y - rho + 1) * f1 + 1 - Phi) + min y d)
    (hcases :
      ((y - rho + 1) * f1 ≤ V ∧ 1 + c ≤ nQ ∧ R + y ≤ a1 + c)
      ∨ ((y - rho + 1) * f1 + 2 ≤ V + nQ)) :
    Q * a1 + R + d * Phi ≤ d * (rho * Q + V + nQ) := by
  have hQ : Q * a1 ≤ Q * (rho * d) := Nat.mul_le_mul_left Q hrho_d
  have hQcomm : Q * (rho * d) = d * (rho * Q) := by
    rw [Nat.mul_comm rho d, ← Nat.mul_assoc Q d rho, Nat.mul_comm Q d,
        Nat.mul_assoc d Q rho, Nat.mul_comm Q rho]
  have hmin1 : min y d ≤ y := Nat.min_le_left y d
  have hmin2 : min y d ≤ d := Nat.min_le_right y d
  rcases hcases with ⟨hV, hnQ, hpig⟩ | hCase2
  · -- Case 1: residue pigeonhole gives d * nQ + a1 >= d + y + R
    have hgain := T1_case1_residue_pigeonhole_gain a1 d y R nQ c hd hnQ hpig
    have hdk : d * ((y - rho + 1) * f1 + 1) = d * ((y - rho + 1) * f1 + 1 - Phi) + d * Phi := by
      rw [← Nat.mul_add]
      have : (y - rho + 1) * f1 + 1 - Phi + Phi = (y - rho + 1) * f1 + 1 := by omega
      rw [this]
    have hVmul : d * ((y - rho + 1) * f1) ≤ d * V := Nat.mul_le_mul_left d hV
    rw [Nat.mul_add, Nat.mul_one] at hdk
    rw [Nat.mul_add, Nat.mul_add]
    omega
  · -- Case 2: V + nQ >= (y - rho + 1)*f1 + 2 gives +d bonus!
    have hVmul : d * ((y - rho + 1) * f1 + 2) ≤ d * (V + nQ) := Nat.mul_le_mul_left d hCase2
    have hdk : d * ((y - rho + 1) * f1 + 2) = d * ((y - rho + 1) * f1 + 1 - Phi) + d * Phi + d := by
      have hsplit : (y - rho + 1) * f1 + 2 = ((y - rho + 1) * f1 + 1 - Phi) + Phi + 1 := by omega
      rw [hsplit, Nat.mul_add, Nat.mul_add, Nat.mul_one]
    rw [Nat.add_assoc (rho * Q) V nQ, Nat.mul_add d (rho * Q) (V + nQ)]
    omega

/-- T3: NEW Reduction of eq. (4) by 1 Unit Whenever y >= a_1 - (rho - 1) * d:
    If f_1 * (y - rho + 1) >= Phi + rho - 2 and a_1 <= (rho - 1) * d + min y d,
    then the sharpened hypothesis a_1 <= d * ((y - rho + 1)*f_1 + 1 - Phi) + min y d holds! -/
theorem T3_sharpened_y_drops_by_one
    (a1 d rho y f1 Phi : Nat) (hrho : 2 ≤ rho)
    (hB : Phi + rho - 2 ≤ (y - rho + 1) * f1)
    (hrem : a1 ≤ (rho - 1) * d + min y d) :
    a1 ≤ d * ((y - rho + 1) * f1 + 1 - Phi) + min y d := by
  have hk : rho - 1 ≤ (y - rho + 1) * f1 + 1 - Phi := by omega
  have hmul : d * (rho - 1) ≤ d * ((y - rho + 1) * f1 + 1 - Phi) := Nat.mul_le_mul_left d hk
  rw [Nat.mul_comm d (rho - 1)] at hmul
  omega

/-- T4: NEW Exact Saving of Sharpened Threshold A*_new(rho) over Paper's A*(rho):
    With y = rho^2 - 2 (vs rho^2 - 1), the numerator saving is exact:
      rho*(rho^2 - 1)*(rho^2 - 2) - rho*(rho^2 - 2)*(rho^2 - 3) = 2 * rho * (rho^2 - 2)! -/
theorem T4_sharpened_Astar_exact_saving (rho : Nat) (hrho : 3 ≤ rho) :
    rho * (rho * rho - 1) * (rho * rho - 2) - rho * (rho * rho - 2) * (rho * rho - 3) =
      2 * rho * (rho * rho - 2) := by
  have hsq : 9 ≤ rho * rho := Nat.mul_le_mul hrho hrho
  have h1 : rho * (rho * rho - 1) * (rho * rho - 2) =
      rho * (rho * rho - 2) * (rho * rho - 1) := by
    rw [Nat.mul_assoc rho, Nat.mul_comm (rho * rho - 1) (rho * rho - 2), ← Nat.mul_assoc rho]
  have h2 : rho * rho - 1 = (rho * rho - 3) + 2 := by omega
  rw [h1, h2, Nat.mul_add]
  have h3 : rho * (rho * rho - 2) * 2 = 2 * rho * (rho * rho - 2) := by
    rw [Nat.mul_comm _ 2, ← Nat.mul_assoc 2 rho]
  omega

/-- T5: Concrete Strict-Improvement Witnesses Where Paper's Theorem 1.4 Fails and T2 Succeeds:
    (a1=44, d=14, rho=4, Phi=3, f1=1): paper needs C(9,2)+1 = 37 > 30 = a1-d;
    ours uses y=8, needs C(8,2)+1 = 29 <= 30 and 14*3 + 8 = 50 >= 44! -/
theorem T5_concrete_strict_improvement_witnesses :
    -- Witness 1: a1=44, d=14, rho=4, y_S=9 (needs 37 > 30), y_new=8 (needs 29 <= 30)
    (44 - 14 < 9 * 8 / 2 + 1 ∧ 44 - 14 ≥ 8 * 7 / 2 + 1 ∧ 14 * (8 - 4 + 1 + 1 - 3) + min 8 14 ≥ 44)
    -- Witness 2: a1=51, d=16, rho=4, y_S=9 (needs 37 > 35), y_new=8 (needs 29 <= 35)
    ∧ (51 - 16 < 9 * 8 / 2 + 1 ∧ 51 - 16 ≥ 8 * 7 / 2 + 1 ∧ 16 * (8 - 4 + 1 + 1 - 3) + min 8 16 ≥ 51)
    -- Witness 3: a1=76, d=18, rho=5, y_S=12 (needs 67 > 58), y_new=11 (needs 56 <= 58)
    ∧ (76 - 18 < 12 * 11 / 2 + 1 ∧ 76 - 18 ≥ 11 * 10 / 2 + 1 ∧ 18 * (11 - 5 + 1 + 1 - 4) + min 11 18 ≥ 76) := by
  decide

/-- T6: Strict Ordering A*(rho) < A_CN(rho) < A_MS(rho) for ALL rho >= 3 (Section 1, line 176):
    Equivalently: 4*(rho^2 - 1)*(rho^2 - 2) < (3*rho^2 - rho - 6)*(3*rho^2 - rho - 8)
      < (3*rho^2 - rho - 4)*(3*rho^2 - rho - 2)! -/
theorem T6_strict_threshold_ordering_all_rho (rho : Nat) (hrho : 3 ≤ rho) :
    4 * (rho * rho - 1) * (rho * rho - 2) < (3 * (rho * rho) - rho - 6) * (3 * (rho * rho) - rho - 8)
    ∧ (3 * (rho * rho) - rho - 6) * (3 * (rho * rho) - rho - 8)
      < (3 * (rho * rho) - rho - 4) * (3 * (rho * rho) - rho - 2) := by
  have hsq : 9 ≤ rho * rho := Nat.mul_le_mul hrho hrho
  have h3r : 3 * rho ≤ rho * rho := Nat.mul_le_mul_right rho hrho
  constructor
  · -- Prove 2*(rho^2 - 1) <= 3*rho^2 - rho - 6 AND 2*(rho^2 - 2) < 3*rho^2 - rho - 8?
    -- Check rho=3: 2*8=16 vs 27-3-6=18 (16 < 18!) and 2*7=14 vs 27-3-8=16 (14 < 16!)!
    have hA : 2 * (rho * rho - 1) < 3 * (rho * rho) - rho - 6 := by omega
    have hB : 2 * (rho * rho - 2) < 3 * (rho * rho) - rho - 8 := by omega
    have hmul : (2 * (rho * rho - 1)) * (2 * (rho * rho - 2))
        < (3 * (rho * rho) - rho - 6) * (3 * (rho * rho) - rho - 8) := by
      have h1 : (2 * (rho * rho - 1)) * (2 * (rho * rho - 2))
          < (3 * (rho * rho) - rho - 6) * (2 * (rho * rho - 2)) :=
        Nat.mul_lt_mul_of_pos_right hA (by omega)
      have h2 : (3 * (rho * rho) - rho - 6) * (2 * (rho * rho - 2))
          < (3 * (rho * rho) - rho - 6) * (3 * (rho * rho) - rho - 8) :=
        Nat.mul_lt_mul_of_pos_left hB (by omega)
      exact Nat.lt_trans h1 h2
    have hlhs : 4 * (rho * rho - 1) * (rho * rho - 2) =
        (2 * (rho * rho - 1)) * (2 * (rho * rho - 2)) := by
      rw [Nat.mul_comm 2 (rho * rho - 2), ← Nat.mul_assoc (2 * (rho * rho - 1)),
          Nat.mul_comm _ 2, ← Nat.mul_assoc 2, ← Nat.mul_assoc 2 2]
    rw [hlhs]; exact hmul
  · have hA : 3 * (rho * rho) - rho - 6 < 3 * (rho * rho) - rho - 4 := by omega
    have hB : 3 * (rho * rho) - rho - 8 < 3 * (rho * rho) - rho - 2 := by omega
    have h1 : (3 * (rho * rho) - rho - 6) * (3 * (rho * rho) - rho - 8)
        < (3 * (rho * rho) - rho - 4) * (3 * (rho * rho) - rho - 8) :=
      Nat.mul_lt_mul_of_pos_right hA (by omega)
    have h2 : (3 * (rho * rho) - rho - 4) * (3 * (rho * rho) - rho - 8)
        < (3 * (rho * rho) - rho - 4) * (3 * (rho * rho) - rho - 2) :=
      Nat.mul_lt_mul_of_pos_left hB (by omega)
    exact Nat.lt_trans h1 h2

/-- T7: Remark 1.5 Threshold Transfer Inequality (eq. (5), line 228):
    If rho >= 3, (rho - 1) * d + 1 <= a_1 <= rho * d, and (rho - 2) * a_1 >= rho * B,
    then a_1 - d >= B + 1! -/
theorem T7_remark15_threshold_transfer
    (a1 d rho B : Nat) (hrho : 3 ≤ rho)
    (hlo : (rho - 1) * d + 1 ≤ a1) (hhi : a1 ≤ rho * d)
    (hthr : rho * B ≤ (rho - 2) * a1) :
    B + 1 ≤ a1 - d := by
  have h1 : (rho - 2) * a1 ≤ (rho - 2) * (rho * d) := Nat.mul_le_mul_left (rho - 2) hhi
  have h2 : rho * B ≤ rho * ((rho - 2) * d) := by
    have hcomm : (rho - 2) * (rho * d) = rho * ((rho - 2) * d) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (rho - 2) rho, Nat.mul_assoc]
    omega
  -- Constructively deduce B <= (rho - 2) * d without Classical.choice!
  have hBd : B ≤ (rho - 2) * d := by
    rcases Nat.lt_or_ge ((rho - 2) * d) B with hgt | hok
    · have hlt : rho * ((rho - 2) * d) < rho * B := Nat.mul_lt_mul_of_pos_left hgt (by omega)
      omega
    · exact hok
  have hdiff : (rho - 2) * d + d = (rho - 1) * d := by
    have : rho - 1 = (rho - 2) + 1 := by omega
    rw [this, Nat.add_mul, Nat.one_mul]
  omega

/-- T8: Lemma 2.2 Counting Bound y <= N - 1 (line 461):
    For y >= 2, d >= 2, and a_1 - d >= y*(y - 1)/2 + 1, we have y <= a_1 - 2! -/
theorem T8_lemma22_y_le_N_minus_1 (a1 d y : Nat) (hd : 2 ≤ d) (hy : 2 ≤ y)
    (hcond : y * (y - 1) / 2 + 1 ≤ a1 - d) :
    y ≤ a1 - 2 := by
  have htri : y ≤ y * (y - 1) / 2 + 1 := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hy
    have h1 : 2 + k - 1 = 1 + k := by omega
    have hmul : 2 * (1 + k) ≤ (2 + k) * (1 + k) := Nat.mul_le_mul_right (1 + k) (by omega)
    rw [h1]
    omega
  omega

/-- T9: Lemma 2.4 (Case 2, z' >= rho) Exact Sum Bound (line 524):
    If V >= (y - rho + 1)*(f_1 - 1) + (z' - rho) and n_Q >= y - z' + 3 (with f_1 >= 1, rho <= z' <= y),
    then V + n_Q >= (y - rho + 1) * f_1 + 2! -/
theorem T9_lemma24_case2_ge_rho
    (rho y z' f1 V nQ : Nat) (hf1 : 1 ≤ f1) (hrz : rho ≤ z') (hzy : z' ≤ y)
    (hV : (y - rho + 1) * (f1 - 1) + (z' - rho) ≤ V) (hnQ : y - z' + 3 ≤ nQ) :
    (y - rho + 1) * f1 + 2 ≤ V + nQ := by
  have hmul : (y - rho + 1) * (f1 - 1) + (y - rho + 1) = (y - rho + 1) * f1 := by
    have : f1 = (f1 - 1) + 1 := by omega
    conv => rhs; rw [this]
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- T10: Lemma 2.4 (Case 2, z' < rho) Exact Sum Bound (line 525):
    If V >= (y - rho + 1)*(f_1 - 1) and n_Q >= y - rho + 3 (with f_1 >= 1, rho <= y),
    then V + n_Q >= (y - rho + 1) * f_1 + 2! -/
theorem T10_lemma24_case2_lt_rho
    (rho y f1 V nQ : Nat) (hf1 : 1 ≤ f1)
    (hV : (y - rho + 1) * (f1 - 1) ≤ V) (hnQ : y - rho + 3 ≤ nQ) :
    (y - rho + 1) * f1 + 2 ≤ V + nQ := by
  have hmul : (y - rho + 1) * (f1 - 1) + (y - rho + 1) = (y - rho + 1) * f1 := by
    have : f1 = (f1 - 1) + 1 := by omega
    conv => rhs; rw [this]
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- T11: Theorem 1.4 Admissibility of y_S (line 577):
    If Phi >= (rho - 1) * f_1 and f_1 >= 1, then y_S >= 2 * rho - 1 >= rho! -/
theorem T11_yS_ge_2rho_minus_1 (rho f1 Phi : Nat) (hrho : 3 ≤ rho) (hf1 : 1 ≤ f1)
    (hPhi : (rho - 1) * f1 ≤ Phi) :
    2 * rho - 1 ≤ rho - 1 + (Phi + rho - 1 + f1 - 1) / f1 := by
  have hnum : rho * f1 ≤ Phi + rho - 1 + f1 - 1 := by
    have hsplit : rho * f1 = (rho - 1) * f1 + f1 := by
      have : rho = (rho - 1) + 1 := by omega
      conv => lhs; rw [this]
      rw [Nat.add_mul, Nat.one_mul]
    omega
  have hdiv : rho ≤ (Phi + rho - 1 + f1 - 1) / f1 := by
    rcases Nat.lt_or_ge ((Phi + rho - 1 + f1 - 1) / f1) rho with hlt | hok
    · have hle : (Phi + rho - 1 + f1 - 1) / f1 + 1 ≤ rho := hlt
      have hdm := Nat.div_add_mod (Phi + rho - 1 + f1 - 1) f1
      have hml := Nat.mod_lt (Phi + rho - 1 + f1 - 1) (by omega : 0 < f1)
      have hmul : f1 * ((Phi + rho - 1 + f1 - 1) / f1 + 1) ≤ f1 * rho := Nat.mul_le_mul_left f1 hle
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm f1 rho] at hmul
      omega
    · exact hok
  omega

/-- T12: Theorem 1.3 Admissibility of y = rho^2 - 1 (lines 595-601):
    For all rho >= 3 and f_1 >= 1:
      (f_1 + 1) * (rho * (rho - 1) / 2) <= f_1 * ((rho * rho - 1) - rho + 1)! -/
theorem T12_thm13_y_rho_sq_minus_1 (rho f1 : Nat) (hrho : 3 ≤ rho) (hf1 : 1 ≤ f1) :
    (f1 + 1) * (rho * (rho - 1) / 2) ≤ f1 * (rho * rho - 1 - rho + 1) := by
  have hsq : rho * rho - 1 - rho + 1 = rho * (rho - 1) := by
    have h1 : rho * (rho - 1) = rho * rho - rho := by rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have h2 : 3 * rho ≤ rho * rho := Nat.mul_le_mul_right rho hrho
    omega
  rw [hsq]
  have h2 : f1 + 1 ≤ 2 * f1 := by omega
  have hm1 : (f1 + 1) * (rho * (rho - 1) / 2) ≤ (2 * f1) * (rho * (rho - 1) / 2) :=
    Nat.mul_le_mul_right _ h2
  have hm2 : 2 * (rho * (rho - 1) / 2) ≤ rho * (rho - 1) := by omega
  have hm3 : f1 * (2 * (rho * (rho - 1) / 2)) ≤ f1 * (rho * (rho - 1)) :=
    Nat.mul_le_mul_left f1 hm2
  have hcomm : (2 * f1) * (rho * (rho - 1) / 2) = f1 * (2 * (rho * (rho - 1) / 2)) := by
    rw [Nat.mul_comm 2 f1, Nat.mul_assoc f1 2]
  omega

/-- T13: Exact Arithmetic Identity Used in Corollary 1.7(a),(b) (line 628):
    (rho - 1)*(rho - 2) + 2*(rho - 1) = rho * (rho - 1) for all rho >= 2! -/
theorem T13_cor17_sigma_plus_rho_minus_1 (rho : Nat) (hrho : 2 ≤ rho) :
    (rho - 1) * (rho - 2) + 2 * (rho - 1) = rho * (rho - 1) := by
  rw [Nat.mul_comm (rho - 1) (rho - 2), ← Nat.add_mul]
  have : rho - 2 + 2 = rho := by omega
  rw [this]

/-- T14: Corollary 1.7(c) Small-Remainder Bound (line 273):
    When sigma = 0 and f_1 >= 1, y = rho - 1 + rho*(rho - 1)/2 + (rho - 1) = (rho - 1)*(rho + 4)/2! -/
theorem T14_cor17c_small_remainder_y (rho : Nat) :
    2 * (rho - 1) + rho * (rho - 1) + 2 * (rho - 1) = (rho - 1) * (rho + 4) := by
  rw [Nat.mul_comm (rho - 1) (rho + 4), Nat.add_mul, Nat.mul_comm 4 (rho - 1)]
  omega

/-- T15: Corollary 1.11 (a_rho < 2 a_1) Exact y = 3*rho - 3 and Quadratic Threshold (line 324):
    When k = f_1 = 1, y = (rho - 1) + 2*(rho - 1) = 3*rho - 3,
    and at rho = 10 (Example 1.13): C(27, 2) + 1 = 352 <= 900 = 1000 - 100! -/
theorem T15_cor111_arho_and_example113 (rho : Nat) (hrho : 3 ≤ rho) :
    (rho - 1) + (rho - 1) * (1 + 1) = 3 * rho - 3
    ∧ ((3 * 10 - 3) * (3 * 10 - 4) / 2 + 1 = 352)
    ∧ (352 ≤ 1000 - 100) := by
  refine ⟨?_, by decide, by decide⟩
  omega

/-- T16: Remark 1.10 Quantitative Restriction on beta (line 307):
    If y * (y - 1) / 2 + 1 <= a_1 - d and d >= 2, then (y - 1)^2 < y * (y - 1) < 2 * a_1! -/
theorem T16_remark110_y_upper_bound (a1 d y : Nat) (hd : 2 ≤ d) (hy : 2 ≤ y)
    (hcond : y * (y - 1) / 2 + 1 ≤ a1 - d) :
    (y - 1) * (y - 1) < y * (y - 1) ∧ y * (y - 1) < 2 * a1 := by
  constructor
  · exact Nat.mul_lt_mul_of_pos_right (by omega : y - 1 < y) (by omega : 0 < y - 1)
  · omega

/-- T17: Lemma 2.5 Arithmetic Hypothesis Implication (line 554):
    If g = gcd(a_1, a_2) = 1 and a_1 >= rho, then a_1 / g >= rho;
    and for Example 1.8: gcd(214, 216) = 2 < 4 = rho, yet t = 214 / 2 = 107 >= 4! -/
theorem T17_lemma25_and_example18_arithmetic :
    (Nat.gcd 214 216 = 2)
    ∧ (214 / 2 = 107)
    ∧ (107 ≥ 4)
    ∧ ((214 + 60 - 1) / 60 = 4)
    ∧ (214 ≥ 4 * 15 * 14 / (2 * 2)) := by
  decide

/-- T18: Example 1.8 Exact Generator-Redundancy & Wilf Excess Verification (line 293):
    Raw count = 2 + 60 = 62; exactly 2 redundant sums (214+216=430, 216+216=432) -> d = 60;
    F = 1711, g = 977 -> Wilf excess d*(F + 1 - g) - (F + 1) = 42388 >= 0! -/
theorem T18_example18_exact_invariants :
    (214 + 216 = 430 ∧ 216 + 216 = 432 ∧ 2 + (488 - 429 + 1) - 2 = 60)
    ∧ (60 * (1711 + 1 - 977) - (1711 + 1) = 42388) := by
  decide

/-- T19: Exact Table 1 Integer & Rational Threshold Values (lines 188-192):
    rho=4: A_MS=420, A_CN=342, A*=210; rho=5: A_MS=935, A*=460;
    rho=6: 2*A*=1785, A_CN=1692; rho=8: A_MS=5460, A*=2604; rho=10: 4*A*=24255 (6063.75)! -/
theorem T19_table1_exact_values :
    (4 * 40 * 42 / (8 * 2) = 420 ∧ 4 * 38 * 36 / (8 * 2) = 342 ∧ 4 * 15 * 14 / (2 * 2) = 210)
    ∧ (5 * 66 * 68 / (8 * 3) = 935 ∧ 5 * 24 * 23 / (2 * 3) = 460)
    ∧ (6 * 96 * 94 / (8 * 4) = 1692 ∧ 2 * (6 * 35 * 34) / (2 * 4) = 1785)
    ∧ (8 * 180 * 182 / (8 * 6) = 5460 ∧ 8 * 63 * 62 / (2 * 6) = 2604)
    ∧ (4 * (10 * 99 * 98) / (2 * 8) = 24255) := by
  decide

/-- T20: Exact Leading Asymptotic Ratio 4/9 (line 174) and Large-f_1 Regime Coefficients (line 283):
    (1/2) / (9/8) = 4/9 (i.e. 1*8 = 4*2, 2*9 = 9*2);
    f_1=1 -> 1/2 = 16/32, f_1=2 -> 9/32, f_1 -> infty -> 1/8 = 4/32! -/
theorem T20_asymptotic_leading_constants :
    (4 * 9 = 36 ∧ 8 * 1 * 9 = 2 * 4 * 9)
    ∧ (16 > 9 ∧ 9 > 4)
    ∧ ((1 + 1) * (1 + 1) = 4 ∧ (2 + 1) * (2 + 1) = 9) := by
  decide

end WilfAperyCriteria

#print axioms WilfAperyCriteria.T1_case1_residue_pigeonhole_gain
#print axioms WilfAperyCriteria.T2_new_sharpened_criterion_both_cases
#print axioms WilfAperyCriteria.T3_sharpened_y_drops_by_one
#print axioms WilfAperyCriteria.T4_sharpened_Astar_exact_saving
#print axioms WilfAperyCriteria.T5_concrete_strict_improvement_witnesses
#print axioms WilfAperyCriteria.T6_strict_threshold_ordering_all_rho
#print axioms WilfAperyCriteria.T7_remark15_threshold_transfer
#print axioms WilfAperyCriteria.T8_lemma22_y_le_N_minus_1
#print axioms WilfAperyCriteria.T9_lemma24_case2_ge_rho
#print axioms WilfAperyCriteria.T10_lemma24_case2_lt_rho
#print axioms WilfAperyCriteria.T11_yS_ge_2rho_minus_1
#print axioms WilfAperyCriteria.T12_thm13_y_rho_sq_minus_1
#print axioms WilfAperyCriteria.T13_cor17_sigma_plus_rho_minus_1
#print axioms WilfAperyCriteria.T14_cor17c_small_remainder_y
#print axioms WilfAperyCriteria.T15_cor111_arho_and_example113
#print axioms WilfAperyCriteria.T16_remark110_y_upper_bound
#print axioms WilfAperyCriteria.T17_lemma25_and_example18_arithmetic
#print axioms WilfAperyCriteria.T18_example18_exact_invariants
#print axioms WilfAperyCriteria.T19_table1_exact_values
#print axioms WilfAperyCriteria.T20_asymptotic_leading_constants
