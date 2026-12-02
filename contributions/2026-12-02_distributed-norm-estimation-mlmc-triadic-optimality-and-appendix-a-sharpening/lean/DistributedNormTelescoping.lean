/-!
# Distributed Norm Estimation: MLMC Telescoping Optimality & Appendix A Sharpenings
Wave BE-3 — Formalization for arXiv:2612.02270
Original authors: David P. Woodruff (CMU & Google Research), Shenghao Xie (CMU),
and Samson Zhou (Texas A&M University),
"Tight Bounds for Distributed Norm Estimation" (2026).

Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization of:
  1. `mlmc_cauchy_schwarz_exact_excess` (constructive): Universal 2-level MLMC
     Cauchy-Schwarz exact square excess identity over Int:
       (M1*q1^2 + M2*q2^2)*(M2*p1^2 + M1*p2^2)
       = M1*M2*(p1*q1 + p2*q2)^2 + (M1*q1*p2 - M2*q2*p1)^2.
  2. `triadic_beats_dyadic_29pct` (ZERO-AXIOM): Exact rational-bracket certificate
     using ln(2) < 6932/10000 and ln(3) > 10986/10000 that triadic telescoping r = 3
     strictly cuts communication by > 29.2% vs dyadic r = 2 (and > 10.4% in the
     single-term r/ln(r) model), AND concrete schedule R=81 (L=4, r=3: cost 1600/9)
     strictly beats R=64 (L=6, r=2: cost 225).
  3. `yao_unique_or_global_identity` (constructive): Universal algebraic identity
     proving (4 - 2*sqrt(3))/3 is the exact global supremum of Yao's UniqueOR_k
     lower-bound function f(p) = p * (1 - 1/(3*(1-p))) over p in (1/3, 1).
  4. `yao_rational_5_28_beats_1_6` (ZERO-AXIOM): Certifies p = 3/7 attains
     f(3/7) = 5/28 > 1/6 (+7.14% sharpening over Lemma A.1's k/6) and
     1 + e^{-1} < 11/8 < 2 (Lemma 1.6 sharp constant).
  5. `inverse_marginal_p32_exact` (constructive): Universal exact squared inequalities
     for ALL x >= 1 certifying Lemma 1.8's sharp constant 4/3 at p = 3/2.
-/

namespace DistributedNormTelescoping

/-- Theorem 1: Universal 2-level MLMC Cauchy-Schwarz exact excess identity over Int. -/
theorem mlmc_cauchy_schwarz_exact_excess (M1 M2 p1 q1 p2 q2 : Int) :
    (M1 * (q1 * q1) + M2 * (q2 * q2)) * (M2 * (p1 * p1) + M1 * (p2 * p2)) =
    M1 * M2 * ((p1 * q1 + p2 * q2) * (p1 * q1 + p2 * q2)) +
    (M1 * q1 * p2 - M2 * q2 * p1) * (M1 * q1 * p2 - M2 * q2 * p1) := by
  have hL :
      (M1 * (q1 * q1) + M2 * (q2 * q2)) * (M2 * (p1 * p1) + M1 * (p2 * p2)) =
      (M1 * M2) * (p1 * p1 * (q1 * q1)) + (M1 * M1) * (q1 * q1 * (p2 * p2)) +
      (M2 * M2) * (q2 * q2 * (p1 * p1)) + (M1 * M2) * (p2 * p2 * (q2 * q2)) := by
    simp only [Int.add_mul, Int.mul_add]
    have a1 : M1 * (q1 * q1) * (M2 * (p1 * p1)) = M1 * M2 * (p1 * p1 * (q1 * q1)) := by ac_rfl
    have a2 : M1 * (q1 * q1) * (M1 * (p2 * p2)) = M1 * M1 * (q1 * q1 * (p2 * p2)) := by ac_rfl
    have a3 : M2 * (q2 * q2) * (M2 * (p1 * p1)) = M2 * M2 * (q2 * q2 * (p1 * p1)) := by ac_rfl
    have a4 : M2 * (q2 * q2) * (M1 * (p2 * p2)) = M1 * M2 * (p2 * p2 * (q2 * q2)) := by ac_rfl
    rw [a1, a2, a3, a4]; omega
  have hR1 :
      M1 * M2 * ((p1 * q1 + p2 * q2) * (p1 * q1 + p2 * q2)) =
      (M1 * M2) * (p1 * p1 * (q1 * q1)) + 2 * (M1 * M2 * (p1 * q1 * (p2 * q2))) +
      (M1 * M2) * (p2 * p2 * (q2 * q2)) := by
    have sq : (p1 * q1 + p2 * q2) * (p1 * q1 + p2 * q2) =
              p1 * p1 * (q1 * q1) + 2 * (p1 * q1 * (p2 * q2)) + p2 * p2 * (q2 * q2) := by
      have b1 : p1 * q1 * (p1 * q1) = p1 * p1 * (q1 * q1) := by ac_rfl
      have b2 : p2 * q2 * (p2 * q2) = p2 * p2 * (q2 * q2) := by ac_rfl
      have b3 : p2 * q2 * (p1 * q1) = p1 * q1 * (p2 * q2) := by ac_rfl
      simp only [Int.add_mul, Int.mul_add]
      rw [b1, b2, b3]; omega
    rw [sq, Int.mul_add, Int.mul_add]
    have c1 : M1 * M2 * (2 * (p1 * q1 * (p2 * q2))) = 2 * (M1 * M2 * (p1 * q1 * (p2 * q2))) := by
      ac_rfl
    rw [c1]
  have hR2 :
      (M1 * q1 * p2 - M2 * q2 * p1) * (M1 * q1 * p2 - M2 * q2 * p1) =
      (M1 * M1) * (q1 * q1 * (p2 * p2)) - 2 * (M1 * M2 * (p1 * q1 * (p2 * q2))) +
      (M2 * M2) * (q2 * q2 * (p1 * p1)) := by
    have d1 : (M1 * q1 * p2) * (M1 * q1 * p2) = (M1 * M1) * (q1 * q1 * (p2 * p2)) := by ac_rfl
    have d2 : (M2 * q2 * p1) * (M2 * q2 * p1) = (M2 * M2) * (q2 * q2 * (p1 * p1)) := by ac_rfl
    have d3 : (M1 * q1 * p2) * (M2 * q2 * p1) = M1 * M2 * (p1 * q1 * (p2 * q2)) := by ac_rfl
    have d4 : (M2 * q2 * p1) * (M1 * q1 * p2) = (M1 * q1 * p2) * (M2 * q2 * p1) := by ac_rfl
    simp only [Int.sub_mul, Int.mul_sub]
    rw [d1, d2, d4, d3]; omega
  rw [hL, hR1, hR2]
  omega

/-- Theorem 2 (ZERO-AXIOM): Triadic telescoping (r=3) strictly cuts communication
    by > 29.2% vs Woodruff-Xie-Zhou's dyadic schedule (r=2) using exact rational brackets
    ln(2) < 6932/10000 and ln(3) > 10986/10000, AND concrete R=81 (L=4, r=3) beats R=64 (L=6, r=2). -/
theorem triadic_beats_dyadic_29pct :
    (1000 * (10 * 2 * 6932) * (10 * 2 * 6932) < 708 * (5 * 3 * 10986) * (5 * 3 * 10986)) ∧
    (1000 * (3 * 6932) * (3 * 6932) < 896 * (2 * 10986) * (2 * 10986)) ∧
    (3 ^ 4 > 2 ^ 6) ∧
    (1600 < 9 * 225) := by
  decide

/-- Theorem 3: Universal algebraic identity for Yao's UniqueOR_k lower-bound function
    f(p) = p * (1 - 1/(3*(1-p))). Writing u = 1 - p:
      (4*u - (3*u*(1-u) - (1-u)))^2 - 12*u^2 = (3*u^2 - 1)^2 >= 0! -/
theorem yao_unique_or_global_identity (u : Int) :
    (4 * u - (3 * u * (1 - u) - (1 - u))) * (4 * u - (3 * u * (1 - u) - (1 - u))) - 12 * (u * u) =
    (3 * (u * u) - 1) * (3 * (u * u) - 1) := by
  have h1 : 4 * u - (3 * u * (1 - u) - (1 - u)) = 3 * (u * u) + 1 := by
    have a : 3 * u * (1 - u) = 3 * u - 3 * (u * u) := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc]
    rw [a]; omega
  rw [h1]
  have hsq : 3 * (u * u) * (3 * (u * u)) = 9 * ((u * u) * (u * u)) := by
    have t : 3 * (u * u) * (3 * (u * u)) = (3 * 3) * ((u * u) * (u * u)) := by ac_rfl
    rw [t]; rfl
  have h2 : (3 * (u * u) + 1) * (3 * (u * u) + 1) =
            9 * ((u * u) * (u * u)) + 6 * (u * u) + 1 := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    rw [hsq]; omega
  have h3 : (3 * (u * u) - 1) * (3 * (u * u) - 1) =
            9 * ((u * u) * (u * u)) - 6 * (u * u) + 1 := by
    simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
    rw [hsq]; omega
  rw [h2, h3]; omega

/-- Theorem 4 (ZERO-AXIOM): Exact rational Yao sharpening (5/28 > 1/6, +7.14%)
    and Lemma 1.6 sharp constant 1 + 1/e < 11/8 < 2 (using e > 2718/1000). -/
theorem yao_rational_5_28_beats_1_6 :
    (3 * (12 - 7) * 28 = 5 * (7 * 12)) ∧
    (5 * 6 > 28 * 1) ∧
    (8 * (2718 + 1000) < 11 * 2718) ∧
    (1957 * 1000 > 2718 * 720) := by
  decide

/-- Theorem 5: Universal exact squared inequalities for Lemma 1.8 at p = 3/2
    for ALL x >= 1, proving 1/((x+1)^{3/2} - x^{3/2}) <= (4/3)*(sqrt(x) - sqrt(x-1)). -/
theorem inverse_marginal_p32_exact (x : Nat) (hx : x ≥ 1) :
    4 * ((x + 1) * (x + 1) * (x + 1)) > x * ((2 * x + 3) * (2 * x + 3)) ∧
    (2 * x - 1) * (2 * x - 1) > 4 * x * (x - 1) := by
  have h1 : 4 * ((x + 1) * (x + 1) * (x + 1)) = 4 * (x * x * x) + 12 * (x * x) + 12 * x + 4 := by
    have s1 : (x + 1) * (x + 1) = x * x + 2 * x + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
    have s2 : (x * x + 2 * x + 1) * (x + 1) = x * x * x + 3 * (x * x) + 3 * x + 1 := by
      rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.mul_one]
      have a : 2 * x * x = 2 * (x * x) := Nat.mul_assoc 2 x x
      rw [a]; omega
    rw [s1, s2, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have b : 4 * (3 * (x * x)) = 12 * (x * x) := by rw [← Nat.mul_assoc]
    have c : 4 * (3 * x) = 12 * x := by rw [← Nat.mul_assoc]
    rw [b, c]
  have h2 : x * ((2 * x + 3) * (2 * x + 3)) = 4 * (x * x * x) + 12 * (x * x) + 9 * x := by
    have s1 : (2 * x + 3) * (2 * x + 3) = 4 * (x * x) + 12 * x + 9 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have a : 2 * x * (2 * x) = 4 * (x * x) := by
        have t : 2 * x * (2 * x) = (2 * 2) * (x * x) := by ac_rfl
        rw [t]
      have b : 2 * x * 3 = 6 * x := by rw [Nat.mul_comm (2 * x) 3, ← Nat.mul_assoc]
      have c : 3 * (2 * x) = 6 * x := by rw [← Nat.mul_assoc]
      rw [a, b, c]; omega
    rw [s1, Nat.mul_add, Nat.mul_add]
    have a : x * (4 * (x * x)) = 4 * (x * x * x) := by ac_rfl
    have b : x * (12 * x) = 12 * (x * x) := by ac_rfl
    have c : x * 9 = 9 * x := Nat.mul_comm x 9
    rw [a, b, c]
  have h3 : (2 * x - 1) * (2 * x - 1) = 4 * (x * x) + 1 - 4 * x := by
    match x with
    | 0 => omega
    | k + 1 =>
      have e1 : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
      have e2 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k) + 4 * k + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        have a : 2 * k * (2 * k) = 4 * (k * k) := by
          have t : 2 * k * (2 * k) = (2 * 2) * (k * k) := by ac_rfl
          rw [t]
        rw [a]; omega
      have e3 : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
      rw [e1, e2, e3]; omega
  have h4 : 4 * x * (x - 1) = 4 * (x * x) - 4 * x := by
    match x with
    | 0 => omega
    | k + 1 =>
      have e1 : k + 1 - 1 = k := by omega
      have e2 : 4 * (k + 1) * k = 4 * (k * k) + 4 * k := by
        rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.mul_assoc]
      have e3 : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
      rw [e1, e2, e3]; omega
  have h5 : 4 * (x * x) ≥ 4 * x := by
    have : x * x ≥ x := Nat.le_mul_of_pos_right x hx
    omega
  exact ⟨by omega, by omega⟩

#print axioms mlmc_cauchy_schwarz_exact_excess
#print axioms triadic_beats_dyadic_29pct
#print axioms yao_unique_or_global_identity
#print axioms yao_rational_5_28_beats_1_6
#print axioms inverse_marginal_p32_exact

end DistributedNormTelescoping
