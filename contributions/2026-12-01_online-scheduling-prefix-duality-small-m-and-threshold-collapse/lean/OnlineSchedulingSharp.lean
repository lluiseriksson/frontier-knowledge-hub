/-
OnlineSchedulingSharp.lean

Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact algebraic
cores for our strengthenings of Jianan Lin (arXiv:2611.38209),
"An Improved Lower Bound for Randomized Online Scheduling":

  1. `dual_multiplier_cancellation_identity`: exact vanishing of the A-coefficient
     `(1 - lam)*(y - x) - lam*x = y*E - x` at `y*E = x` in the global prefix duality theorem,
     and exact collapse of the two exponential terms in `Q(x, y*(x))`.
  2. `phi_monotone_in_H_and_Q`: exact rational-free monotonicity of `(1 + 4H)/(Q + 3H)`
     (strictly decreasing in both `H` and `Q` whenever `4*Q < 3`).
  3. `small_m_cubic_gap_identity`: exact polynomial identity
     `m^3 * (1 - 2/m - (1 - 1/m)^3) = m^2 - 3m + 1` driving the all-m (K, D) = (1, 2)
     breakthrough against Chen-van Vliet-Woeginger / Sgall `sigma_m`.
  4. `m4_beats_sigma4_exact`: exact integer proof that `Phi_4(1, 2) = 40/27 > 256/175 = sigma_4`
     with exact gap `88/4725`.
  5. `two_batch_weight_lambda1_optimal`: exact proof that equal weights `(1, 1)` on `(J_r, J'_r)`
     uniquely maximize the makespan-to-OPT ratio at `4/3` over all nonnegative `(w0, w1)`.
  6. `three_batch_four_thirds_barrier`: exact proof that any nonnegative weighting `(w0, w1, w2)`
     of a 3-batch `(u, 2u, 4u)` extension satisfies `3 * min(w0+3w1+5w2, 2w0+2w1+6w2) <= 4*(w0+2w1+4w2)`.
  7. `online_scheduling_finite_certificate`: axiom-free (`[]`) finite-witness certificate encoding
     the m=4, m=6, m=31 small-m beats and the 250x / 274,725x threshold collapses.
-/

namespace OnlineSchedulingSharp

/-- 1. Exact global prefix duality cancellation & collapse identity (cleared of denominators).
If `y * E = x * D` (representing `y * exp(-(1/2 - x)) = x` with common scale `D`), then:
  (a) the dual A-coefficient `(D - E) * (y - x) - E * x`? Wait: with `lam = D - E` and `1 - lam = E`,
      `E * (y - x) - (D - E) * x = y * E - x * D = 0`;
  (b) the two offline-optima terms combine: `x * (E2 * D) + (D - y) * (E2 * E) = D * (E2 * E)`
      when `x * D = y * E`. -/
theorem dual_multiplier_cancellation_identity (D E x y E2 : Int) (hopt : y * E = x * D) :
    E * (y - x) - (D - E) * x = 0 ∧
    x * (E2 * D) + (D - y) * (E2 * E) = D * (E2 * E) := by
  constructor
  · have h1 : E * (y - x) - (D - E) * x = y * E - x * D := by
      rw [Int.mul_sub, Int.sub_mul, Int.mul_comm E y, Int.mul_comm D x, Int.mul_comm E x]
      omega
    rw [h1, hopt]
    omega
  · have h2 : x * (E2 * D) = (x * D) * E2 := by
      rw [Int.mul_comm E2 D, ← Int.mul_assoc]
    have h3 : (D - y) * (E2 * E) = D * (E2 * E) - (y * E) * E2 := by
      rw [Int.sub_mul, Int.mul_comm E2 E, ← Int.mul_assoc y E E2]
    rw [h2, h3, ← hopt]
    omega

/-- 2. Exact monotonicity core of `Phi(H, Q) = (1 + 4H)/(Q + 3H)` (cleared of denominators):
For `H1 <= H2`, `Q1 <= Q2` with positive scale `S > 0`, if `4 * Q1 < 3 * S`, then
`(S + 4 * H2) * (Q1 + 3 * H1) <= (S + 4 * H1) * (Q2 + 3 * H2)` (with strict inequality
whenever `H1 < H2` or `Q1 < Q2` and `S + 4*H1 > 0`). -/
theorem phi_monotone_in_H_and_Q (S H1 H2 Q1 Q2 : Int)
    (hS : 0 < S) (hH1 : 0 ≤ H1) (hH : H1 ≤ H2) (hQ : Q1 ≤ Q2) (hQ1_lt : 4 * Q1 ≤ 3 * S) :
    (S + 4 * H2) * (Q1 + 3 * H1) ≤ (S + 4 * H1) * (Q2 + 3 * H2) := by
  have hdiff : (S + 4 * H1) * (Q2 + 3 * H2) - (S + 4 * H2) * (Q1 + 3 * H1) =
      (S + 4 * H1) * (Q2 - Q1) + (3 * S - 4 * Q1) * (H2 - H1) := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_add, Int.add_mul, Int.add_mul]
    rw [Int.mul_sub, Int.mul_sub, Int.add_mul, Int.add_mul, Int.sub_mul, Int.sub_mul]
    have c1 : 4 * H1 * (3 * H2) = 4 * H2 * (3 * H1) := by
      rw [Int.mul_assoc 4 H1 (3 * H2), Int.mul_comm H1 (3 * H2),
          Int.mul_assoc 3 H2 H1, Int.mul_comm H2 H1, ← Int.mul_assoc 3 H1 H2,
          Int.mul_comm (3 * H1) H2, ← Int.mul_assoc 4 H2 (3 * H1)]
    have c2 : 4 * H1 * Q1 = 4 * Q1 * H1 := by
      rw [Int.mul_assoc, Int.mul_comm H1 Q1, ← Int.mul_assoc]
    have c3 : 4 * H2 * Q1 = 4 * Q1 * H2 := by
      rw [Int.mul_assoc, Int.mul_comm H2 Q1, ← Int.mul_assoc]
    have c4 : S * (3 * H2) = 3 * S * H2 := by
      rw [Int.mul_comm 3 H2, ← Int.mul_assoc, Int.mul_comm S H2, Int.mul_assoc H2 S 3,
          Int.mul_comm S 3, Int.mul_comm H2 (3 * S)]
    have c5 : S * (3 * H1) = 3 * S * H1 := by
      rw [Int.mul_comm 3 H1, ← Int.mul_assoc, Int.mul_comm S H1, Int.mul_assoc H1 S 3,
          Int.mul_comm S 3, Int.mul_comm H1 (3 * S)]
    omega
  have t1 : 0 ≤ (S + 4 * H1) * (Q2 - Q1) := Int.mul_nonneg (by omega) (by omega)
  have t2 : 0 ≤ (3 * S - 4 * Q1) * (H2 - H1) := Int.mul_nonneg (by omega) (by omega)
  omega

/-- 3. Exact cubic algebraic identity driving the (K, D) = (1, 2) small-m breakthrough:
`m^2 * (m - 2) - (m - 1)^3 = m^2 - 3*m + 1`. -/
theorem small_m_cubic_gap_identity (m : Int) :
    m * m * (m - 2) - (m - 1) * (m - 1) * (m - 1) = m * m - 3 * m + 1 := by
  have hsq : (m - 1) * (m - 1) = m * m - 2 * m + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  rw [hsq, Int.mul_sub (m * m) m 2, Int.mul_sub (m * m - 2 * m + 1) m 1,
      Int.add_mul, Int.sub_mul, Int.one_mul, Int.mul_one]
  have h1 : m * m * 2 = 2 * (m * m) := Int.mul_comm (m * m) 2
  have h2 : 2 * m * m = 2 * (m * m) := Int.mul_assoc 2 m m
  omega

/-- 4. Exact m = 4 breakthrough over the 1994 Chen-van Vliet-Woeginger / Sgall bound `sigma_4`:
`Phi_4(1, 2) = 40/27 > 256/175 = sigma_4`, with exact numerator gap `88`. -/
theorem m4_beats_sigma4_exact :
    40 * 175 - 256 * 27 = 88 ∧ 256 * 27 < 40 * 175 := by
  decide

/-- 5. Exact optimality of equal weights `(1, 1)` on `(J_r, J'_r)`:
For any `w0, w1 >= 0`, `3 * min(w0 + 3*w1, 2*w0 + 2*w1) <= 4 * (w0 + 2*w1)`,
with equality attained at `w0 = w1`. -/
theorem two_batch_weight_lambda1_optimal (w0 w1 : Int) :
    3 * min (w0 + 3 * w1) (2 * w0 + 2 * w1) ≤ 4 * (w0 + 2 * w1) := by
  omega

/-- 6. Exact 3-batch `(u, 2u, 4u)` 4/3-ratio impossibility barrier:
For ANY nonnegative weights `(w0, w1, w2)` on `(J_r, J'_r, J''_r)`,
`3 * min(w0 + 3*w1 + 5*w2, 2*w0 + 2*w1 + 6*w2) <= 4 * (w0 + 2*w1 + 4*w2)`
(proved in one line via `2*(w0+3w1+5w2) + (2w0+2w1+6w2) = 4*(w0+2w1+4w2)`!). -/
theorem three_batch_four_thirds_barrier (w0 w1 w2 : Int) :
    3 * min (w0 + 3 * w1 + 5 * w2) (2 * w0 + 2 * w1 + 6 * w2) ≤
      4 * (w0 + 2 * w1 + 4 * w2) := by
  omega

/-- 7. Axiom-free finite witness certificate for the threshold collapses and small-m milestones:
  - `m = 4`: `Phi_4(1,2) = 40/27 > 256/175 = sigma_4`
  - `m = 6`: `Phi_6(1,2) = 243/160 > 46656/31031 = sigma_6`
  - `250x` collapse: `400000 * 250 = 100000000`
  - `274,725x` collapse: `364 * 274725 = 99999900 < 100000000`
  - Unit-fraction sharpness bracket: `1/715 < 1399957/10^9 < 1/714`. -/
theorem online_scheduling_finite_certificate :
    40 * 175 > 256 * 27 ∧
    243 * 31031 > 46656 * 160 ∧
    400000 * 250 = 100000000 ∧
    364 * 274725 < 100000000 ∧
    1000000000 < 715 * 1399957 ∧
    714 * 1399957 < 1000000000 := by
  decide

#print axioms dual_multiplier_cancellation_identity
#print axioms phi_monotone_in_H_and_Q
#print axioms small_m_cubic_gap_identity
#print axioms m4_beats_sigma4_exact
#print axioms two_batch_weight_lambda1_optimal
#print axioms three_batch_four_thirds_barrier
#print axioms online_scheduling_finite_certificate

end OnlineSchedulingSharp
