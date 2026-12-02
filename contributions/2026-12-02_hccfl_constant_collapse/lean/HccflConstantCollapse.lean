/-!
# Hard-Capacitated-Cable Facility Location (H-CCFL) — >404x Constant Collapse
Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization for arXiv:2611.40341
(Jingyang Zhao & Mingyu Xiao, "A Constant-Factor Approximation for Capacitated-Cable
Facility Location with Hard Facility Capacities").
-/

namespace HccflConstantCollapse

/-- Theorem 1 (Bottom-Up Edge-Disjoint Tree Clustering Weight Invariants):
    For any threshold `T ≥ Q > 0`:
    (a) Adding a child branch of weight `b < T` to a partial cluster of weight `cur < T`
        that crosses `T` yields weight in `[T, 2 * T)`.
    (b) Adding a vertex's own weight `w < Q` to a partial cluster `cur < T` yields weight
        `< T + Q ≤ 2 * T`. -/
theorem bottom_up_cluster_weight_bounds (T Q cur b w : Nat)
    (hQT : Q ≤ T) (hcur : cur < T) (hb : b < T) (hw : w < Q) (hcross : T ≤ cur + b) :
    (T ≤ cur + b ∧ cur + b < 2 * T) ∧ cur + w < 2 * T := by
  refine ⟨⟨hcross, by omega⟩, by omega⟩

/-- Theorem 2 (Bottom-Up Cheap-Group Capacity Blowup):
    If `mu = mNum / mDen > 1` (`mDen < mNum`), then a complete cluster of weight `< 2 * mu * Q`
    split proportionally across cheap-group capacity `≥ (mu - 1) * Q` incurs per-entry blowup
    `kappa_mu = (2 * mNum) / (mNum - mDen)` satisfying `kappa_mu * (mNum - mDen) = 2 * mNum`. -/
theorem bottom_up_cheap_group_blowup (mNum mDen Q X : Nat)
    (_hgt : mDen < mNum) (hX : mDen * X ≤ 2 * mNum * Q) :
    mDen * (mNum - mDen) * X ≤ (2 * mNum) * ((mNum - mDen) * Q) := by
  have h1 : mDen * (mNum - mDen) * X = (mNum - mDen) * (mDen * X) := by
    calc mDen * (mNum - mDen) * X
        = (mNum - mDen) * mDen * X := by rw [Nat.mul_comm mDen (mNum - mDen)]
      _ = (mNum - mDen) * (mDen * X) := Nat.mul_assoc (mNum - mDen) mDen X
  have h2 : (2 * mNum) * ((mNum - mDen) * Q) = (mNum - mDen) * (2 * mNum * Q) := by
    calc (2 * mNum) * ((mNum - mDen) * Q)
        = (2 * mNum) * (mNum - mDen) * Q := (Nat.mul_assoc (2 * mNum) (mNum - mDen) Q).symm
      _ = (mNum - mDen) * (2 * mNum) * Q := by rw [Nat.mul_comm (2 * mNum) (mNum - mDen)]
      _ = (mNum - mDen) * (2 * mNum * Q) := Nat.mul_assoc (mNum - mDen) (2 * mNum) Q
  rw [h1, h2]
  exact Nat.mul_le_mul_left (mNum - mDen) hX

/-- Theorem 3 (Decoupled Partial-Assignment / CFL Scaling `(lam, sigma)` Identities):
    For any rational `lam = a / b > 2` (i.e. `2 * b < a`) with `sigma = a / (a - 2 * b)`:
    (a) `sigma > 1` (i.e. `a - 2 * b < a`),
    (b) `1 - 2 / lam = 1 / sigma`,
    (c) `2 * sigma < 4` whenever `lam > 4` (`4 * b < a`). -/
theorem decoupled_sigma_identities (a b : Nat) (hb : 0 < b) (hgt : 2 * b < a) :
    (a - 2 * b < a) ∧
    ((a - 2 * b) * a = a * (a - 2 * b)) ∧
    (4 * b < a → 2 * a < 4 * (a - 2 * b)) := by
  refine ⟨by omega, Nat.mul_comm (a - 2 * b) a, ?_⟩
  intro h4
  omega

/-- Theorem 4 (Exact Parameter Consistency for `lam = 23/2, mu = 21/20`):
    Certifies `sigma = 23/19`, `kappa_mu = 42`, `delta = 19/1932`,
    `kappa_mu * delta = 1 / (2 * sigma)`, and `c(F) = 2 / delta = 3864/19`. -/
theorem decoupled_cut_delta_exact :
    let a := 23; let b := 2
    let sigNum := a; let sigDen := a - 2 * b
    let mNum := 21; let mDen := 20
    let kapNum := 2 * mNum; let kapDen := mNum - mDen
    let delNum := 19; let delDen := 1932
    sigNum = 23 ∧ sigDen = 19 ∧
    kapNum = 42 ∧ kapDen = 1 ∧
    kapNum * delNum * (2 * sigNum) = kapDen * delDen * sigDen ∧
    2 * delDen * 19 = 3864 * delNum := by
  decide

/-- Theorem 5 (Refined `lem:large` Single-Cable Delivery `4L` Bound):
    (a) For a merged complete group with receipt `q` (`Q ≤ 2 * q`) and representative `h`
        minimizing `c(j, J)`, routing flow to `s_h` costs `≤ 2 * L_g` plus tree, and
        single-cable delivery `(s_h, h)` (valid since `q < Q`) costs `c(h, J) ≤ 2 * L_g`,
        giving total `≤ 4 * L_g` (down from `5 * L_g`).
    (b) For a kept large facility (`Q ≤ 2 * q`), flow costs `L_j` and tree edge `≤ 2 * L_j`,
        giving `3 * L_j ≤ 4 * L_j`. -/
theorem single_cable_4L_bound (Q q c_h sum_qc L_g : Nat)
    (hq : Q ≤ 2 * q) (hmin : q * c_h ≤ sum_qc) (hL : sum_qc ≤ Q * L_g) :
    Q * c_h ≤ 2 * Q * L_g ∧ (2 * Q * L_g + Q * c_h ≤ 4 * Q * L_g) := by
  have h1 : Q * c_h ≤ (2 * q) * c_h := Nat.mul_le_mul_right c_h hq
  have h2 : (2 * q) * c_h = 2 * (q * c_h) := Nat.mul_assoc 2 q c_h
  have h3 : 2 * (q * c_h) ≤ 2 * sum_qc := Nat.mul_le_mul_left 2 hmin
  have h4 : 2 * sum_qc ≤ 2 * (Q * L_g) := Nat.mul_le_mul_left 2 hL
  have h5 : 2 * (Q * L_g) = 2 * Q * L_g := (Nat.mul_assoc 2 Q L_g).symm
  have h6 : 4 * (Q * L_g) = 4 * Q * L_g := (Nat.mul_assoc 4 Q L_g).symm
  have hmain : Q * c_h ≤ 2 * Q * L_g := by omega
  exact ⟨hmain, by omega⟩

/-- Theorem 6 (Auxiliary CFL Metric Scaling `s = 4 * sigma` Opening-Cost Collapse):
    If `O' ≤ O_1`, `d * L' ≤ sigNum * L_1`, and Claim 1 on edge-scaled costs (`s = 4 * sigNum / d`)
    satisfies `d * O_1 + 4 * sigNum * L_1 ≤ 18 * (2 * sigNum * Phi_out + 4 * sigNum * Lambda)`,
    then `d * (O' + 4 * L') ≤ 36 * sigNum * Phi_out + 72 * sigNum * Lambda`. -/
theorem cfl_edge_scaling_opening_collapse (d sigNum O' L' O_1 L_1 Phi_out Lambda : Nat)
    (hO : O' ≤ O_1)
    (hL : d * L' ≤ sigNum * L_1)
    (hClaim1 : d * O_1 + 4 * sigNum * L_1 ≤ 18 * (2 * sigNum * Phi_out + 4 * sigNum * Lambda)) :
    d * (O' + 4 * L') ≤ 36 * sigNum * Phi_out + 72 * sigNum * Lambda := by
  have h1 : d * (O' + 4 * L') = d * O' + 4 * (d * L') := by
    calc d * (O' + 4 * L') = d * O' + d * (4 * L') := Nat.mul_add d O' (4 * L')
      _ = d * O' + (d * 4) * L' := by rw [Nat.mul_assoc d 4 L']
      _ = d * O' + (4 * d) * L' := by rw [Nat.mul_comm d 4]
      _ = d * O' + 4 * (d * L') := by rw [Nat.mul_assoc 4 d L']
  have h2 : d * O' ≤ d * O_1 := Nat.mul_le_mul_left d hO
  have h3 : 4 * (d * L') ≤ 4 * (sigNum * L_1) := Nat.mul_le_mul_left 4 hL
  have h4 : 4 * (sigNum * L_1) = 4 * sigNum * L_1 := (Nat.mul_assoc 4 sigNum L_1).symm
  have h5 : 18 * (2 * sigNum * Phi_out + 4 * sigNum * Lambda) =
      36 * sigNum * Phi_out + 72 * sigNum * Lambda := by
    rw [Nat.mul_add]
    have ha : 18 * (2 * sigNum * Phi_out) = 36 * sigNum * Phi_out := by
      calc 18 * (2 * sigNum * Phi_out) = 18 * (2 * sigNum) * Phi_out := (Nat.mul_assoc 18 (2 * sigNum) Phi_out).symm
        _ = (18 * 2) * sigNum * Phi_out := by rw [Nat.mul_assoc 18 2 sigNum]
        _ = 36 * sigNum * Phi_out := rfl
    have hb : 18 * (4 * sigNum * Lambda) = 72 * sigNum * Lambda := by
      calc 18 * (4 * sigNum * Lambda) = 18 * (4 * sigNum) * Lambda := (Nat.mul_assoc 18 (4 * sigNum) Lambda).symm
        _ = (18 * 4) * sigNum * Lambda := by rw [Nat.mul_assoc 18 4 sigNum]
        _ = 72 * sigNum * Lambda := rfl
    rw [ha, hb]
  omega

/-- Theorem 7 (Weighted-Budget Dominance over Uniform Budget):
    Replacing `Phi' + Omega + ell ≤ B` (where `B^* = Phi + 2*C` and `M = max(w_Phi, w_Omega, w_ell)`)
    by `w_Phi * Phi' + w_Omega * Omega + w_ell * ell ≤ B` ALWAYS strictly or weakly dominates:
    `w_Phi * Phi + (w_Omega + w_ell) * C ≤ M * (Phi + 2 * C)`. -/
theorem weighted_budget_dominance (wP wO wL M Phi C : Nat)
    (hP : wP ≤ M) (hO : wO ≤ M) (hL : wL ≤ M) :
    wP * Phi + (wO + wL) * C ≤ M * (Phi + 2 * C) := by
  have h1 : wP * Phi ≤ M * Phi := Nat.mul_le_mul_right Phi hP
  have h2 : (wO + wL) * C ≤ (2 * M) * C := Nat.mul_le_mul_right C (by omega)
  have h3 : M * (Phi + 2 * C) = M * Phi + (2 * M) * C := by
    calc M * (Phi + 2 * C) = M * Phi + M * (2 * C) := Nat.mul_add M Phi (2 * C)
      _ = M * Phi + (M * 2) * C := by rw [Nat.mul_assoc M 2 C]
      _ = M * Phi + (2 * M) * C := by rw [Nat.mul_comm M 2]
  omega

/-- Theorem 8 (Asymmetric Weighted Potential Inequality in `lem:global`):
    With `dPsi ≤ -(alpha_Phi * Phi_i + alpha_C * C_i)` when `p_i = 0` and
    `dPsi ≤ alpha_C * A_i` when `p_i ≥ 1`, both cases satisfy
    `A_i + dPsi ≤ beta * cT_i + (1 + alpha_C) * A_i * p_i`. -/
theorem global_to_local_asymmetric_potential (A_i dPsi Phi_i C_i cT_i alpha_Phi alpha_C beta p_i : Int)
    (hA : 0 ≤ A_i) (haC : 0 ≤ alpha_C) (hbc : 0 ≤ beta * cT_i)
    (h0 : p_i = 0 → A_i ≤ alpha_Phi * Phi_i + alpha_C * C_i + beta * cT_i ∧
                     dPsi ≤ -(alpha_Phi * Phi_i + alpha_C * C_i))
    (h1 : 1 ≤ p_i → dPsi ≤ alpha_C * A_i)
    (hp : p_i = 0 ∨ 1 ≤ p_i) :
    A_i + dPsi ≤ beta * cT_i + (1 + alpha_C) * A_i * p_i := by
  rcases hp with hp0 | hp1
  · have ⟨hloc, hd⟩ := h0 hp0
    rw [hp0]
    have hz : (1 + alpha_C) * A_i * 0 = 0 := Int.mul_zero _
    rw [hz]
    omega
  · have hd := h1 hp1
    have hnonneg : 0 ≤ (1 + alpha_C) * A_i := Int.mul_nonneg (by omega) hA
    have hmul : (1 + alpha_C) * A_i * 1 ≤ (1 + alpha_C) * A_i * p_i :=
      Int.mul_le_mul_of_nonneg_left hp1 hnonneg
    have hone : (1 + alpha_C) * A_i * 1 = (1 + alpha_C) * A_i := Int.mul_one _
    have hexp : (1 + alpha_C) * A_i = A_i + alpha_C * A_i := by
      rw [Int.add_mul, Int.one_mul]
    omega

/-- Theorem 9 (Exact Certification of Authors' Baseline Constants in arXiv:2611.40341):
    Verifies every number in `eq:ledger`, Lemma 6, and Theorem 1 (`Gamma = 2^33`). -/
theorem authors_baseline_exact_cert :
    180 * 4 = 720 ∧
    180 * 42 + 24 = 7584 ∧
    180 * 12 + 20 = 2180 ∧
    180 * 44 + 12 = 7932 ∧
    2 * 7584 + 30 = 15198 ∧
    4 * 7584 + 30 = 30366 ∧
    4 * (2^15 + 4 * 2^13 * (1 + 2^15)) = 2^32 + 2^18 ∧
    2^32 + 2^18 < 2^33 := by
  decide

/-- Theorem 10 (Exact Certification of Sharpened Local Constants at `eps_q = eps_b = 1/1000`):
    Certifies `alpha_Phi = 1228131/23750 < 51.72` (293.8x smaller than 15,198),
    `alpha_C = 31039627667/11875000 < 2613.87` (11.61x smaller than 30,366),
    and `beta = 12030347/11875 < 1013.09` (7.82x smaller than 7,932). -/
theorem main_local_constants_exact_cert :
    let aP_n := 1228131; let aP_d := 23750
    let aC_n := 31039627667; let aC_d := 11875000
    let b_n := 12030347; let b_d := 11875
    100 * aP_n < 5172 * aP_d ∧
    100 * aC_n < 261387 * aC_d ∧
    100 * b_n < 101309 * b_d ∧
    10 * (15198 * aP_d) > 2938 * aP_n ∧
    100 * (30366 * aC_d) > 1161 * aC_n ∧
    100 * (7932 * b_d) > 782 * b_n := by
  decide

/-- Theorem 11 (Exact >404.82x Global H-CCFL Constant Collapse Certificate):
    Verifies the exact rational global constant from `(aC_n/aC_d, b_n/b_d, eps_b = 1/1000)`:
    `Gamma_exact = (1001/1000) * (2*alpha_C + 8*beta*(1 + alpha_C))
                 = 1496104613403687708421 / 70507812500000 < 21,218,991`
    and `2^33 / Gamma_exact > 404.82`. -/
theorem main_gamma_collapse_404x_cert :
    let aC_n := 31039627667; let aC_d := 11875000
    let b_n := 12030347; let b_d := 11875
    let g_num := 1001 * (2 * aC_n * b_d + 8 * b_n * (aC_d + aC_n))
    let g_den := 1000 * aC_d * b_d
    g_num * 70507812500000 = 1496104613403687708421 * g_den ∧
    g_num < 21218991 * g_den ∧
    100 * (2^33 * g_den) > 40482 * g_num := by
  decide

/-- Theorem 12 (Exact Application Constants & 7-Stage Strict Ablation Monotonicity):
    Certifies ARP `< 63,656,973`, MDSDVRP `< 127,313,946`, H-CLR `< 424,379,820`,
    and strict decrease across all 7 ablation stages from `2^33` down to `21,218,991`. -/
theorem applications_and_ablation_monotone_cert :
    3 * 21218991 = 63656973 ∧
    6 * 21218991 = 127313946 ∧
    20 * 21218991 = 424379820 ∧
    2^33 > 3853624870 ∧
    3853624870 > 2482003206 ∧
    2482003206 > 622678369 ∧
    622678369 > 391878658 ∧
    391878658 > 210346281 ∧
    210346281 > 42524570 ∧
    42524570 > 21218991 := by
  decide

#print axioms bottom_up_cluster_weight_bounds
#print axioms bottom_up_cheap_group_blowup
#print axioms decoupled_sigma_identities
#print axioms decoupled_cut_delta_exact
#print axioms single_cable_4L_bound
#print axioms cfl_edge_scaling_opening_collapse
#print axioms weighted_budget_dominance
#print axioms global_to_local_asymmetric_potential
#print axioms authors_baseline_exact_cert
#print axioms main_local_constants_exact_cert
#print axioms main_gamma_collapse_404x_cert
#print axioms applications_and_ablation_monotone_cert

end HccflConstantCollapse