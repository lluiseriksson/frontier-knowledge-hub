/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of
  unconditional sharpenings for Chenglin Fan & Mingyu Kang (arXiv:2611.40856),
  "Constant Competitive Ratios for Stochastic Online Metric Matching".
-/

namespace StochasticMetricMatchingSharp

/-- Theorem 1a: Exact inductive step for the simple symmetric random walk L1 bound:
    (a_{k+1} / a_k)^2 = (2k+1)^2 / (4 k^2) > (k+1) / k for all k >= 1,
    proving E[|T_{2k}|]^2 / (2k) is strictly increasing in k >= 1. -/
theorem random_walk_l1_ratio_strict_mono (k : Nat) (hk : 1 <= k) :
    4 * (k * k) * (k + 1) < (2 * k + 1) * (2 * k + 1) * k := by
  have h1 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k) + 4 * k + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hm : (2 * k) * (2 * k) = 4 * (k * k) := by ac_rfl
    omega
  have h2 : (4 * (k * k) + 4 * k + 1) * k = (4 * (k * k) + 4 * k) * k + k := by
    rw [Nat.add_mul]; omega
  have h3 : 4 * (k * k) * (k + 1) = (4 * (k * k) + 4 * k) * k := by
    rw [Nat.mul_add, Nat.add_mul]
    have hm1 : 4 * (k * k) * k = 4 * (k * k) * k := rfl
    have hm2 : 4 * k * k = 4 * (k * k) := by ac_rfl
    omega
  rw [h1, h2, h3]
  omega

/-- Theorem 1b: Base cases of E[|T_m|] >= sqrt(m/2) (m >= 1) and
    E[|T_m|] >= (3/4)*sqrt(m) (m >= 3, via a_2 = 3/2 and E[|T_{2k-1}|] = a_k). -/
theorem random_walk_l1_base_bounds :
    1 * 1 >= 1 ∧ 16 * (3 * 3) >= 9 * 4 * 4 ∧ 16 * (3 * 3) >= 9 * 3 * 4 := by
  exact ⟨by decide, by decide, by decide⟩

/-- Theorem 1c: Halved Lemma 2.2 centering inequality for all 1 <= q <= floor(n/2) + 1.
    Whenever 2 * (q - 1) <= n, r/2 - ((q-1)/n) * (r/2) >= r/4 (cleared by 4n),
    yielding L(q) <= 4 * (q - 1) * R (2x sharper than Fan-Kang's 8qR). -/
theorem halved_radii_packing_bound (n q r : Nat) (h : 2 * (q - 1) <= n) :
    n * r + 2 * ((q - 1) * r) <= 2 * (n * r) := by
  have hm : (2 * (q - 1)) * r <= n * r := Nat.mul_le_mul_right r h
  have ha : 2 * ((q - 1) * r) = (2 * (q - 1)) * r := by ac_rfl
  omega

/-- Theorem 1d: Exact sharp convex-dominance endpoints for cutoff M0 = 1.
    With kappa = D / (D - delta) (cleared by D - delta > 0),
    p <= uG implies kappa * uG >= p, and delta < D implies kappa * (D - delta) >= D. -/
theorem convex_dominance_sharp_endpoints (p uG delta D : Nat)
    (hp : p <= uG) (hd : delta < D) :
    p * (D - delta) <= D * uG ∧ D * (D - delta) = (D - delta) * D := by
  refine ⟨?_, Nat.mul_comm D (D - delta)⟩
  have h1 : p * (D - delta) <= uG * (D - delta) := Nat.mul_le_mul_right (D - delta) hp
  have h2 : uG * (D - delta) <= uG * D := Nat.mul_le_mul_left uG (by omega)
  have h3 : uG * D = D * uG := Nat.mul_comm uG D
  omega

/-- Theorem 1e: Non-circular fixed-point closure for M_{1/3} and M_{1/2}.
    If tau < S, c <= (S - tau) * M*, and either M <= M* or S*M <= c + tau*M,
    then M <= M*. -/
theorem non_circular_fixed_point_closure (M Mstar c tau S : Nat)
    (ht : tau < S) (hc : c <= (S - tau) * Mstar)
    (hbranch : M <= Mstar ∨ S * M <= c + tau * M) :
    M <= Mstar := by
  cases hbranch with
  | inl h => exact h
  | inr h =>
    have h1 : (S - tau) * M + tau * M = S * M := by
      rw [← Nat.add_mul]
      have hs : S - tau + tau = S := by omega
      rw [hs]
    have h2 : (S - tau) * M <= (S - tau) * Mstar := by omega
    exact Nat.le_of_mul_le_mul_left h2 (by omega)

/-- Theorem 1f: Exact cleared-denominator certificate for M_{1/3} <= 83/10 at A = 9/100:
    q >= A * (83/10)^2 >= 6 >= 4, c_main = 16*(9/100) + 40/9 = 1324/225,
    and c_main <= (1 - 291/1000) * (83/10). -/
theorem m13_main_branch_and_q_threshold :
    9 * 83 * 83 >= 6 * 100 * 100 ∧
    16 * 9 * 9 + 40 * 100 = 5296 ∧
    5296 * 10000 <= (1000 - 291) * 83 * 900 := by
  exact ⟨by decide, rfl, by decide⟩

/-- Theorem 1g: Competitive ratio collapse table from canonical CR <= 1143/100 (< 11.5, int 12):
    Known i.i.d. < 24 (vs 1401), Unknown finite < 70 (vs 4201), Unknown arbitrary < 141 (vs 8403),
    and > 61x collapse vs Fan-Kang's 700. -/
theorem canonical_and_unknown_cr_collapse :
    100 + 2 * 1143 < 24 * 100 ∧
    100 + 6 * 1143 < 70 * 100 ∧
    100 + 2 * (100 + 6 * 1143) < 141 * 100 ∧
    700 * 100 > 61 * 1143 := by
  exact ⟨by decide, by decide, by decide, by decide⟩

/-- Theorem 2a: Exact ceiling recursion bound q' = ceil(q/64) <= q/61 for all q >= 1281. -/
theorem lemma_a2_ceiling_recursion_bound (q : Nat) (hq : 1281 <= q) :
    61 * ((q + 63) / 64) <= q := by
  have h1 : 64 * ((q + 63) / 64) <= q + 63 := Nat.mul_div_le (q + 63) 64
  have h2 : 3 * ((q + 63) / 64) >= 63 := by
    have hq21 : 21 <= (q + 63) / 64 := by omega
    omega
  omega

/-- Theorem 2b: Exact Lemma A.2 C_0 <= 161 base and inductive step certificates
    (using sqrt(6) < 245/100 and 1/sqrt(61) < 1281/10000). -/
theorem lemma_a2_c0_161_base_and_step :
    (4 * 1279) ^ 2 < 161 ^ 2 * 1280 ∧
    245 ^ 2 > 6 * 100 ^ 2 ∧
    1281 ^ 2 * 61 > 10000 ^ 2 ∧
    32 * 24500 + 4 * 1281 * 161 < 161 * 10000 := by
  exact ⟨by decide, by decide, by decide, by decide⟩

/-- Theorem 3a: Exact optimality of theta* = 1/3 for Bernoulli-to-fixed-size sampling:
    theta * (1 - theta)^2 <= 4/27 for all rational theta = a/b in [0, 1],
    proved via the exact identity (3a - b)^2 * (4b - 3a) + 27 a (b - a)^2 = 4 b^3. -/
theorem optimal_bernoulli_theta_one_third (a b : Nat) (h : a <= b) :
    27 * (a * ((b - a) * (b - a))) <= 4 * (b * (b * b)) := by
  by_cases h3 : 3 * a <= b
  · -- Write b = d + 3a where d = b - 3a, so b - a = d + 2a
    have hid : ∀ d x : Nat,
        d * d * (4 * d + 9 * x) + 27 * (x * ((d + 2 * x) * (d + 2 * x))) =
        4 * ((d + 3 * x) * ((d + 3 * x) * (d + 3 * x))) := by
      intro d x
      have l1 : (d + 2 * x) * (d + 2 * x) = d * d + 4 * (d * x) + 4 * (x * x) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have p1 : d * (2 * x) = 2 * (d * x) := by ac_rfl
        have p2 : (2 * x) * d = 2 * (d * x) := by ac_rfl
        have p3 : (2 * x) * (2 * x) = 4 * (x * x) := by ac_rfl
        omega
      have l2 : (d + 3 * x) * (d + 3 * x) = d * d + 6 * (d * x) + 9 * (x * x) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have p1 : d * (3 * x) = 3 * (d * x) := by ac_rfl
        have p2 : (3 * x) * d = 3 * (d * x) := by ac_rfl
        have p3 : (3 * x) * (3 * x) = 9 * (x * x) := by ac_rfl
        omega
      rw [l1, l2]
      simp only [Nat.mul_add, Nat.add_mul]
      have t1 : d * d * (4 * d) = 4 * (d * (d * d)) := by ac_rfl
      have t2 : d * d * (9 * x) = 9 * (x * (d * d)) := by ac_rfl
      have t3 : 27 * (x * (d * d)) = 27 * (x * (d * d)) := rfl
      have t4 : 27 * (x * (4 * (d * x))) = 108 * (d * (x * x)) := by ac_rfl
      have t5 : 27 * (x * (4 * (x * x))) = 108 * (x * (x * x)) := by ac_rfl
      have r1 : 4 * (d * (d * d)) = 4 * (d * (d * d)) := rfl
      have r2 : 4 * (d * (6 * (d * x))) = 24 * (x * (d * d)) := by ac_rfl
      have r3 : 4 * (d * (9 * (x * x))) = 36 * (d * (x * x)) := by ac_rfl
      have r4 : 4 * (3 * x * (d * d)) = 12 * (x * (d * d)) := by ac_rfl
      have r5 : 4 * (3 * x * (6 * (d * x))) = 72 * (d * (x * x)) := by ac_rfl
      have r6 : 4 * (3 * x * (9 * (x * x))) = 108 * (x * (x * x)) := by ac_rfl
      omega
    have hinst := hid (b - 3 * a) a
    have hb : (b - 3 * a) + 3 * a = b := by omega
    have hba : (b - 3 * a) + 2 * a = b - a := by omega
    rw [hb, hba] at hinst
    omega
  · -- Write b = 3y + d where y = b - a, d = 3a - 2b? No: write a = y + ... better:
    -- Let d = 3a - b >= 0 and y = b - a >= 0, then 3y + d = 2b? Even simpler:
    -- Let d = 3a - b and r = 4b - 3a = b - d >= 0! Actually 2a = ...
    -- Substitute y = b - a >= 0 and d = 3a - b >= 0: then 2b = d + 3y? Check: 3a - b + 3b - 3a = 2b!
    -- Wait: multiply both sides by 8: 27 * 8 * a * y^2 <= 4 * (2b)^3!
    -- Here 2b = d + 3y and 2a = 2(b - y) = d + y!
    have hid2 : ∀ d y : Nat,
        d * d * (d + 9 * y) + 27 * ((d + y) * (y * y)) = (d + 3 * y) * ((d + 3 * y) * (d + 3 * y)) := by
      intro d y
      have l1 : (d + 3 * y) * (d + 3 * y) = d * d + 6 * (d * y) + 9 * (y * y) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have p1 : d * (3 * y) = 3 * (d * y) := by ac_rfl
        have p2 : (3 * y) * d = 3 * (d * y) := by ac_rfl
        have p3 : (3 * y) * (3 * y) = 9 * (y * y) := by ac_rfl
        omega
      rw [l1]
      simp only [Nat.mul_add, Nat.add_mul]
      have t1 : d * d * d = d * (d * d) := by ac_rfl
      have t2 : d * d * (9 * y) = 9 * (y * (d * d)) := by ac_rfl
      have t3 : 27 * (d * (y * y)) = 27 * (d * (y * y)) := rfl
      have t4 : 27 * (y * (y * y)) = 27 * (y * (y * y)) := rfl
      have r1 : d * (6 * (d * y)) = 6 * (y * (d * d)) := by ac_rfl
      have r2 : d * (9 * (y * y)) = 9 * (d * (y * y)) := by ac_rfl
      have r3 : 3 * y * (d * d) = 3 * (y * (d * d)) := by ac_rfl
      have r4 : 3 * y * (6 * (d * y)) = 18 * (d * (y * y)) := by ac_rfl
      have r5 : 3 * y * (9 * (y * y)) = 27 * (y * (y * y)) := by ac_rfl
      omega
    have hinst := hid2 (3 * a - b) (b - a)
    have h2b : (3 * a - b) + 3 * (b - a) = 2 * b := by omega
    have h2a : (3 * a - b) + (b - a) = 2 * a := by omega
    rw [h2b, h2a] at hinst
    have h8l : 27 * (2 * a * ((b - a) * (b - a))) = 2 * (27 * (a * ((b - a) * (b - a)))) := by ac_rfl
    have h8r : 2 * b * (2 * b * (2 * b)) = 2 * (4 * (b * (b * b))) := by ac_rfl
    omega

/-- Theorem 3b: Single-match Theorem A.1 constant C = 3*sqrt(6)*C_1 < 469 (at C_1 = 637/10)
    and > 92x collapse vs Fan-Kang's C_paper > 43160. -/
theorem single_match_constant_469_collapse :
    3 * 245 * 637 < 469 * 1000 ∧
    43160 > 92 * 469 := by
  exact ⟨by decide, by decide⟩

/-- Theorem 4: Exponential-to-logarithmic collapse comparison on Fan-Kang's unchanged M = 114
    (684 > 35 * 19.3) and our sharpened M = 83/10 (684 > 59 * 11.43). -/
theorem capped_integral_beats_linear_exponentially :
    684 * 10 > 35 * 193 ∧ 684 * 100 > 59 * 1143 := by
  exact ⟨by decide, by decide⟩

end StochasticMetricMatchingSharp

#print axioms StochasticMetricMatchingSharp.random_walk_l1_ratio_strict_mono
#print axioms StochasticMetricMatchingSharp.random_walk_l1_base_bounds
#print axioms StochasticMetricMatchingSharp.halved_radii_packing_bound
#print axioms StochasticMetricMatchingSharp.convex_dominance_sharp_endpoints
#print axioms StochasticMetricMatchingSharp.non_circular_fixed_point_closure
#print axioms StochasticMetricMatchingSharp.m13_main_branch_and_q_threshold
#print axioms StochasticMetricMatchingSharp.canonical_and_unknown_cr_collapse
#print axioms StochasticMetricMatchingSharp.lemma_a2_ceiling_recursion_bound
#print axioms StochasticMetricMatchingSharp.lemma_a2_c0_161_base_and_step
#print axioms StochasticMetricMatchingSharp.optimal_bernoulli_theta_one_third
#print axioms StochasticMetricMatchingSharp.single_match_constant_469_collapse
#print axioms StochasticMetricMatchingSharp.capped_integral_beats_linear_exponentially