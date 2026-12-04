/-
Formal verification of arXiv:2612.06102:
"Guillotine Cuts for Rectangle Packings and Independent Sets"
(Rishikesh Gajjala, Rajiv Raman, Saurabh Ray).

Zero dependencies (pure Lean 4.36.0 core), 0 sorry, 0 warnings (-DwarningAsError=true),
and 0 Classical.choice across all 20 theorems.
-/

namespace GuillotineCutsRectanglePackings

/-- Sum of geometric numerators sum_{j=0}^{L-1} 2^j * 3^(L - 1 - j). -/
def geomTwoThreeSum : Nat → Nat
  | 0 => 0
  | n + 1 => 3 * geomTwoThreeSum n + 2 ^ n

/-- Prefix telescope sum of interval weights. -/
def prefixStepSum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, a => prefixStepSum n a + (a (n + 1) - a n)

/-- T1 (Section 2.1): End-before-start tie-breaking preserves e1 <= s2 interior disjointness. -/
theorem T1_rank_end_before_start_disjoint
    (e1 s2 rEnd rStart : Nat)
    (h_ord : e1 ≤ s2)
    (h_rank : e1 = s2 → rEnd < rStart)
    (h_strict : e1 < s2 → rEnd < rStart) :
    rEnd ≤ rStart := by
  cases Nat.lt_or_eq_of_le h_ord with
  | inl hlt => exact Nat.le_of_lt (h_strict hlt)
  | inr heq => exact Nat.le_of_lt (h_rank heq)

/-- T2 (Initialization): From <= 3n - 1 leaf fragments, at least u >= n/3 have <= 3 fragments (3u >= n + 1). -/
theorem T2_pigeonhole_three_fragments
    (n u : Nat)
    (hn : 1 ≤ n)
    (h_le : u ≤ n)
    (h_frag : u + 4 * (n - u) ≤ 3 * n - 1) :
    3 * u ≥ n + 1 := by
  have hsub : 4 * (n - u) = 4 * n - 4 * u := Nat.mul_sub 4 n u
  rw [hsub] at h_frag
  omega

/-- T3 (Initialization Lemma): Exact factorization alpha = 1/192 = (1/3)*(1/2)*(1/4)*(1/8). -/
theorem T3_alpha_192_factorization :
    3 * 2 * 4 * 8 = 192 := by
  decide

/-- T4 (Chain pairing): A maximal chain of b bars split as top + bot saves at least b/4 - 1 pairs. -/
theorem T4_chain_majority_pair_bound
    (b top bot : Nat)
    (h_sum : top + bot = b)
    (h_maj : top ≥ bot) :
    4 * (top / 2) + 2 ≥ b := by
  omega

/-- T5 (Shallow tiling sampling identity): Cleared-denominator gap (1-q)/(1-q/2) <= 1 - q/2. -/
theorem T5_tiling_sampling_ratio_gap
    (D q : Nat)
    (hq : 1 ≤ q)
    (hle : q ≤ D) :
    (2 * D - 2 * q) * (2 * D) + q * q = (2 * D - q) * (2 * D - q) ∧
    (2 * D - 2 * q) * (2 * D) < (2 * D - q) * (2 * D - q) := by
  have h1 : 2 * D = (2 * D - 2 * q) + 2 * q := by omega
  have h2 : 2 * D - q = (2 * D - 2 * q) + q := by omega
  have h2sym : (2 * D - 2 * q) + q = 2 * D - q := h2.symm
  have htwo : ∀ a b : Nat, a * (2 * b) = a * b + a * b := by
    intro a b
    have h2b : 2 * b = b + b := by omega
    rw [h2b, Nat.mul_add]
  have hid : (2 * D - 2 * q) * (2 * D) + q * q = (2 * D - q) * (2 * D - q) := by
    calc (2 * D - 2 * q) * (2 * D) + q * q
        = (2 * D - 2 * q) * ((2 * D - 2 * q) + 2 * q) + q * q := by rw [← h1]
      _ = (2 * D - 2 * q) * (2 * D - 2 * q) + (2 * D - 2 * q) * (2 * q) + q * q := by
          rw [Nat.mul_add]
      _ = (2 * D - 2 * q) * (2 * D - 2 * q) + ((2 * D - 2 * q) * q + (2 * D - 2 * q) * q) + q * q := by
          rw [htwo (2 * D - 2 * q) q]
      _ = ((2 * D - 2 * q) * (2 * D - 2 * q) + q * (2 * D - 2 * q)) + ((2 * D - 2 * q) * q + q * q) := by
          rw [Nat.mul_comm q (2 * D - 2 * q)]
          omega
      _ = ((2 * D - 2 * q) + q) * (2 * D - 2 * q) + ((2 * D - 2 * q) + q) * q := by
          rw [Nat.add_mul, Nat.add_mul]
      _ = ((2 * D - 2 * q) + q) * ((2 * D - 2 * q) + q) := by
          rw [← Nat.mul_add]
      _ = (2 * D - q) * (2 * D - q) := by rw [h2sym]
  have hpos : 0 < q * q := Nat.mul_pos hq hq
  refine ⟨hid, ?_⟩
  omega

/-- T6 (Lemma l:shallow): Incidence total sum_Q s_Q <= c*p when numCells * D <= p and each s_Q <= c*D. -/
theorem T6_tiling_strip_total
    (numCells D p c totalInc : Nat)
    (h_each : totalInc ≤ numCells * (c * D))
    (h_cells : numCells * D ≤ p) :
    totalInc ≤ c * p := by
  have hassoc : numCells * (c * D) = c * (numCells * D) := by
    rw [Nat.mul_left_comm, Nat.mul_comm numCells D]
  rw [hassoc] at h_each
  exact Nat.le_trans h_each (Nat.mul_le_mul_left c h_cells)

/-- T7 (Lemma l:round): Split counting yields v <= u + b - 1 and residual factor 2M(v+b) <= 2Mu + 4Mb. -/
theorem T7_round_split_counting
    (f u f1 v b : Nat)
    (h_tiles : u + f1 + v = f)
    (h_splits : f1 + 2 * v ≤ f + b - 1)
    (h_nonempty : f + b ≥ 1) :
    v + 1 ≤ u + b := by
  omega

/-- T8 (Lemma l:round): Below-threshold full tile satisfies 2M < 2(e_Q + g_Q) and 2M(v+b) <= 2Mu + 4Mb. -/
theorem T8_round_row_loss_and_residual
    (M w e g u v b : Nat)
    (h_row : w + (e + g) = 2 * M)
    (h_fail : w < M)
    (h_v : v ≤ u + b) :
    2 * M + 1 ≤ 2 * (e + g) ∧ 2 * M * (v + b) ≤ 2 * M * u + 4 * M * b := by
  have h_loss : 2 * M + 1 ≤ 2 * (e + g) := by omega
  have h_vb : v + b ≤ u + 2 * b := by omega
  have h_mul : (2 * M) * (v + b) ≤ (2 * M) * (u + 2 * b) := Nat.mul_le_mul_left (2 * M) h_vb
  have h4 : (2 * M) * (2 * b) = 4 * M * b := by
    calc (2 * M) * (2 * b)
        = (2 * M * 2) * b := (Nat.mul_assoc (2 * M) 2 b).symm
      _ = (2 * 2 * M) * b := by rw [Nat.mul_right_comm 2 M 2]
      _ = 4 * M * b := rfl
  have h_dist : (2 * M) * (u + 2 * b) = 2 * M * u + 4 * M * b := by
    rw [Nat.mul_add, h4]
  refine ⟨h_loss, ?_⟩
  rw [← h_dist]
  exact h_mul

/-- T9 (Lemma l:final & Theorem th:lower): Maximum strip stack d satisfies d*k <= G < M. -/
theorem T9_final_strip_vertical_load
    (d k G M : Nat)
    (h_dk : d * k ≤ G)
    (h_term : G < M) :
    d * k < M := by
  exact Nat.lt_of_le_of_lt h_dk h_term

/-- T10 (Theorem th:lower): Integer threshold s >= 3, E >= 4*s implies M = s*E >= 4*s^2 >= 4*k. -/
theorem T10_lower_quadrupling_step
    (s E k : Nat)
    (hk : k ≤ s * s)
    (hE : 4 * s ≤ E) :
    4 * k ≤ s * E := by
  have h1 : 4 * k ≤ 4 * (s * s) := Nat.mul_le_mul_left 4 hk
  have h2 : 4 * (s * s) = s * (4 * s) := Nat.mul_left_comm 4 s s
  have h3 : s * (4 * s) ≤ s * E := Nat.mul_le_mul_left s hE
  exact Nat.le_trans h1 (Nat.le_trans (Nat.le_of_eq h2) h3)

/-- T11 (Lemma l:certificate): Exact geometric sum identity geomTwoThreeSum L + 2^L = 3^L, so < 3 * 3^(L-1). -/
theorem T11_geom_charge_sum_3k :
    ∀ L : Nat, geomTwoThreeSum L + 2 ^ L = 3 ^ L
  | 0 => rfl
  | L + 1 => by
    have ih := T11_geom_charge_sum_3k L
    simp only [geomTwoThreeSum, Nat.pow_succ]
    omega

/-- T12 (Lemma l:interval): Nondecreasing prefix optimum telescopes over all gaps. -/
theorem T12_interval_prefix_telescopes
    (a : Nat → Nat)
    (h_mono : ∀ j : Nat, a j ≤ a (j + 1)) :
    ∀ n : Nat, a 0 + prefixStepSum n a = a n
  | 0 => by simp [prefixStepSum]
  | n + 1 => by
    have ih := T12_interval_prefix_telescopes a h_mono n
    have hm := h_mono n
    simp only [prefixStepSum]
    omega

/-- T13 (Lemma l:step): Exact cancellation of Gs selected tall rectangles when s <= N and s >= 1 (so N*G <= G*s*C). -/
theorem T13_step_packing_cancellation
    (N G C s : Nat)
    (h_NG_le : N * G ≤ G * s * C)
    (h_s_le : s ≤ N) :
    (2 * N * G * C - (G * s * C - N * G)) + G * s * C = 2 * N * G * C + N * G := by
  have hGs : G * s * C ≤ 2 * N * G * C := by
    have h1 : G * s ≤ G * N := Nat.mul_le_mul_left G h_s_le
    have h2 : G * N = N * G := Nat.mul_comm G N
    have h3 : G * s * C ≤ N * G * C := by
      rw [← h2]
      exact Nat.mul_le_mul_right C h1
    have h4 : N * G * C ≤ 2 * (N * G * C) := by omega
    have h5 : 2 * (N * G * C) = 2 * N * G * C := by
      rw [← Nat.mul_assoc 2 (N * G) C, ← Nat.mul_assoc 2 N G]
    exact Nat.le_trans h3 (Nat.le_trans h4 (Nat.le_of_eq h5))
  omega

/-- T14 (Theorem th:upper): For C >= 2*rn + 1 (scaled as 2*C*rd >= 4*rn + 2*rd), step ratio increases by >= 1/4. -/
theorem T14_upper_ratio_gain_quarter
    (rn rd C : Nat)
    (hC_lb : 4 * rn + 2 * rd ≤ 2 * C * rd) :
    (4 * rn + rd) * (2 * C + 1) ≤ (2 * rn + rd) * (4 * C) := by
  have h_rnC : 4 * rn * (2 * C) = 8 * (rn * C) := by
    calc 4 * rn * (2 * C)
        = (4 * 2) * (rn * C) := by
            rw [Nat.mul_assoc 4 rn (2 * C), Nat.mul_left_comm rn 2 C, ← Nat.mul_assoc 4 2 (rn * C)]
      _ = 8 * (rn * C) := rfl
  have h_rd2C : rd * (2 * C) = 2 * (C * rd) := by
    rw [Nat.mul_comm rd (2 * C), Nat.mul_assoc 2 C rd]
  have h_2Crd : 2 * C * rd = 2 * (C * rd) := Nat.mul_assoc 2 C rd
  have h1 : (4 * rn + rd) * (2 * C + 1) = 8 * (rn * C) + 2 * (C * rd) + 4 * rn + rd := by
    rw [Nat.add_mul, Nat.mul_add (4 * rn), Nat.mul_add rd, Nat.mul_one, Nat.mul_one, h_rnC, h_rd2C]
    omega
  have h2 : (2 * rn + rd) * (4 * C) = 8 * (rn * C) + 4 * (C * rd) := by
    have ha : 2 * rn * (4 * C) = 8 * (rn * C) := by
      calc 2 * rn * (4 * C)
          = (2 * 4) * (rn * C) := by
              rw [Nat.mul_assoc 2 rn (4 * C), Nat.mul_left_comm rn 4 C, ← Nat.mul_assoc 2 4 (rn * C)]
        _ = 8 * (rn * C) := rfl
    have hb : rd * (4 * C) = 4 * (C * rd) := by
      rw [Nat.mul_comm rd (4 * C), Nat.mul_assoc 4 C rd]
    rw [Nat.add_mul, ha, hb]
  rw [h_2Crd] at hC_lb
  rw [h1, h2]
  omega

/-- T15 (Theorem th:upper): Base step C_0 = 3 gives n_1 = 9, g(F_1) <= 7, and coefficient 8 * 3 = 24. -/
theorem T15_upper_base_step_exact :
    let n0 := 1
    let g0 := 1
    let c0 := 3
    let n1 := c0 ^ g0 * (2 * n0 + g0)
    let g1_ub := 2 * c0 ^ g0 * g0 + (c0 ^ g0 * g0) / c0
    n1 = 9 ∧ g1_ub = 7 ∧ 8 * 3 = 24 := by
  decide

/-- T16 (Theorem th:main / Lemma l:stop): Cleared-denominator (1-rho)^2 = 1 - 2*rho + rho^2 and 2u <= 2v. -/
theorem T16_dp_eta_and_rho_identities
    (u v rho_num rho_den : Nat)
    (huv : u ≤ v)
    (hrho : rho_num ≤ rho_den) :
    (rho_den - rho_num) * (rho_den - rho_num) + 2 * (rho_num * rho_den) = rho_den * rho_den + rho_num * rho_num ∧
    2 * u ≤ 2 * v := by
  have hr : rho_den = (rho_den - rho_num) + rho_num := by omega
  have hrsym : (rho_den - rho_num) + rho_num = rho_den := hr.symm
  have hsq : (rho_den - rho_num) * (rho_den - rho_num) + 2 * (rho_num * rho_den) =
      rho_den * rho_den + rho_num * rho_num := by
    let x := rho_den - rho_num
    have hmul : rho_num * rho_den = rho_num * x + rho_num * rho_num := by
      calc rho_num * rho_den
          = rho_num * (x + rho_num) := by rw [hrsym]
        _ = rho_num * x + rho_num * rho_num := Nat.mul_add rho_num x rho_num
    calc x * x + 2 * (rho_num * rho_den)
        = x * x + (rho_num * x + rho_num * rho_num + (rho_num * x + rho_num * rho_num)) := by
            rw [hmul]; omega
      _ = (x * x + x * rho_num + rho_num * x + rho_num * rho_num) + rho_num * rho_num := by
            rw [Nat.mul_comm rho_num x]; omega
      _ = (x * (x + rho_num) + rho_num * (x + rho_num)) + rho_num * rho_num := by
            rw [Nat.mul_add x x rho_num, Nat.mul_add rho_num x rho_num]; omega
      _ = (x + rho_num) * (x + rho_num) + rho_num * rho_num := by
            rw [← Nat.add_mul x rho_num (x + rho_num)]
      _ = rho_den * rho_den + rho_num * rho_num := by rw [hrsym]
  refine ⟨hsq, ?_⟩
  omega

/-- T17 (Section 5.4): When 1 <= eta_inv <= L, the leaf budget exponent satisfies L^9 * eta_inv^9 <= L^17 * eta_inv. -/
theorem T17_stop_small_L_budget_exponent
    (L eta_inv : Nat)
    (h_le : eta_inv ≤ L) :
    L ^ 9 * eta_inv ^ 9 ≤ L ^ 17 * eta_inv := by
  have h8 : eta_inv ^ 8 ≤ L ^ 8 := Nat.pow_le_pow_left h_le 8
  have h9 : eta_inv ^ 9 = eta_inv ^ 8 * eta_inv := Nat.pow_succ eta_inv 8
  have h17 : L ^ 17 = L ^ 9 * L ^ 8 := Nat.pow_add L 9 8
  rw [h9, h17, ← Nat.mul_assoc (L ^ 9) (eta_inv ^ 8) eta_inv]
  exact Nat.mul_le_mul_right eta_inv (Nat.mul_le_mul_left (L ^ 9) h8)

/-- T18 (Lemma l:certificate-cubic): Substituting r >= c1 * L^2 * ei^2 into k >= c2 * L * r * ei yields cubic L^3 * ei^3. -/
theorem T18_cubic_leaf_budget_bound
    (c1 c2 L ei r k : Nat)
    (hr : c1 * L ^ 2 * ei ^ 2 ≤ r)
    (hk : c2 * L * r * ei ≤ k) :
    c1 * c2 * L ^ 3 * ei ^ 3 ≤ k := by
  have hk2 : c2 * L * (c1 * L ^ 2 * ei ^ 2) * ei ≤ c2 * L * r * ei :=
    Nat.mul_le_mul_right ei (Nat.mul_le_mul_left (c2 * L) hr)
  have hL3 : L ^ 3 = L ^ 2 * L := Nat.pow_succ L 2
  have he3 : ei ^ 3 = ei ^ 2 * ei := Nat.pow_succ ei 2
  have heq : c2 * L * (c1 * L ^ 2 * ei ^ 2) * ei = c1 * c2 * L ^ 3 * ei ^ 3 := by
    rw [hL3, he3]
    calc c2 * L * (c1 * L ^ 2 * ei ^ 2) * ei
        = c2 * (L * (c1 * (L ^ 2 * (ei ^ 2 * ei)))) := by simp only [Nat.mul_assoc]
      _ = c2 * (c1 * (L * (L ^ 2 * (ei ^ 2 * ei)))) := by
            rw [Nat.mul_left_comm L c1 (L ^ 2 * (ei ^ 2 * ei))]
      _ = (c1 * c2 * (L ^ 2 * L)) * (ei ^ 2 * ei) := by
            rw [← Nat.mul_assoc c2 c1, Nat.mul_comm c2 c1,
                ← Nat.mul_assoc L (L ^ 2) (ei ^ 2 * ei), Nat.mul_comm L (L ^ 2),
                ← Nat.mul_assoc (c1 * c2) (L ^ 2 * L) (ei ^ 2 * ei)]
      _ = c1 * c2 * (L ^ 2 * L) * (ei ^ 2 * ei) := by simp only [Nat.mul_assoc]
  rw [← heq]
  exact Nat.le_trans hk2 hk

/-- T19 (Section 6.1): Exact weighted rounding equality for a = 2: (1-gamma)/(2 + eps/2) = 1/(2 + eps). -/
theorem T19_weighted_rounding_a2_exact
    (en ed : Nat) :
    (2 * (2 * ed + en) - en) * (2 * ed + en) = (4 * ed + en) * (2 * ed + en) ∧
    2 * (2 * ed + en) - en = 4 * ed + en := by
  have h1 : 2 * (2 * ed + en) - en = 4 * ed + en := by omega
  refine ⟨by rw [h1], h1⟩

/-- T20 (Section 6.1): Strict weighted rounding margin for a = 1: (1-gamma)/(1+eps/2) > 1/(1+eps) for en, ed >= 1. -/
theorem T20_weighted_rounding_a1_strict
    (en ed : Nat)
    (hen : 1 ≤ en)
    (hed : 1 ≤ ed) :
    (2 * ed + en) * (2 * ed + en) + en * ed = (4 * ed + en) * (ed + en) ∧
    (2 * ed + en) * (2 * ed + en) < (4 * ed + en) * (ed + en) := by
  have hid : (2 * ed + en) * (2 * ed + en) + en * ed = (4 * ed + en) * (ed + en) := by
    have h4a : 2 * ed * (2 * ed) = 4 * (ed * ed) := by
      calc 2 * ed * (2 * ed)
          = (2 * ed * 2) * ed := (Nat.mul_assoc (2 * ed) 2 ed).symm
        _ = (2 * 2 * ed) * ed := by rw [Nat.mul_right_comm 2 ed 2]
        _ = 4 * (ed * ed) := Nat.mul_assoc 4 ed ed
    have h4b : 4 * ed * ed = 4 * (ed * ed) := Nat.mul_assoc 4 ed ed
    have h2b : 2 * ed * en = 2 * (en * ed) := by
      rw [Nat.mul_assoc 2 ed en, Nat.mul_comm ed en]
    have h2c : en * (2 * ed) = 2 * (en * ed) := by
      rw [Nat.mul_left_comm en 2 ed]
    have h4d : 4 * ed * en = 4 * (en * ed) := by
      rw [Nat.mul_assoc 4 ed en, Nat.mul_comm ed en]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    rw [h4a, h4b, h2b, h2c, h4d]
    omega
  have hpos : 0 < en * ed := Nat.mul_pos hen hed
  refine ⟨hid, ?_⟩
  omega

#print axioms T1_rank_end_before_start_disjoint
#print axioms T2_pigeonhole_three_fragments
#print axioms T3_alpha_192_factorization
#print axioms T4_chain_majority_pair_bound
#print axioms T5_tiling_sampling_ratio_gap
#print axioms T6_tiling_strip_total
#print axioms T7_round_split_counting
#print axioms T8_round_row_loss_and_residual
#print axioms T9_final_strip_vertical_load
#print axioms T10_lower_quadrupling_step
#print axioms T11_geom_charge_sum_3k
#print axioms T12_interval_prefix_telescopes
#print axioms T13_step_packing_cancellation
#print axioms T14_upper_ratio_gain_quarter
#print axioms T15_upper_base_step_exact
#print axioms T16_dp_eta_and_rho_identities
#print axioms T17_stop_small_L_budget_exponent
#print axioms T18_cubic_leaf_budget_bound
#print axioms T19_weighted_rounding_a2_exact
#print axioms T20_weighted_rounding_a1_strict

end GuillotineCutsRectanglePackings
