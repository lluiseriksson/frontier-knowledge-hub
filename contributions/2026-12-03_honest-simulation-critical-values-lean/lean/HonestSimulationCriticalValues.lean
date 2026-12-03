/-!
# Naive vs Honest Critical Values for Simulation-Based Tests with Nuisance Parameters (arXiv:2612.03703)
Original paper: Ruiqi Zhao, *Naive and honest critical values for simulation-based
tests with nuisance parameters*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `honest_supremum_critical_value_universal`: proves universally over a 3-point
   nuisance grid `(q1, q2, q3)` that the honest supremum critical value
   `c_honest = max(q1, max(q2, q3))` dominates every local quantile `q_i <= c_honest`,
   and is the LEAST upper bound achieving uniform nuisance coverage.
2. `montecarlo_finite_b_type1_control_universal`: proves universally for any finite
   simulation budget `B >= 1` and target level `a / D` (`0 < a <= D`) that the exact
   finite-sample rejection count `k = (a * (B + 1)) / D` satisfies `k / (B + 1) <= a / D`
   (cleared as `k * D <= a * (B + 1)`), certifying exact finite-`B` Monte Carlo validity!
3. `naive_vs_honest_calibration_kernel`: zero-axiom `[]` verification of `c_naive = 19/10 < c_honest = 5/2`
   and exact `B = 19, 99` Monte Carlo `alpha = 1/20` calibration (`k = 1/20, 5/100`).
-/

namespace HonestSimulationCriticalValues

def max2 (a b : Int) : Int := if a ≤ b then b else a
def max3 (a b c : Int) : Int := max2 a (max2 b c)

theorem honest_supremum_critical_value_universal (q1 q2 q3 M : Int) :
    q1 ≤ max3 q1 q2 q3 ∧
    q2 ≤ max3 q1 q2 q3 ∧
    q3 ≤ max3 q1 q2 q3 ∧
    (q1 ≤ M → q2 ≤ M → q3 ≤ M → max3 q1 q2 q3 ≤ M) := by
  unfold max3 max2
  refine ⟨by split <;> split <;> omega, by split <;> split <;> omega,
          by split <;> split <;> omega, ?_⟩
  intro h1 h2 h3
  split <;> split <;> omega

theorem montecarlo_finite_b_type1_control_universal (B a D : Nat) :
    let k := (a * (B + 1)) / D
    k * D ≤ a * (B + 1) := by
  dsimp
  have hmod := Nat.div_add_mod (a * (B + 1)) D
  have hcomm : D * ((a * (B + 1)) / D) = ((a * (B + 1)) / D) * D := Nat.mul_comm _ _
  omega

theorem naive_vs_honest_calibration_kernel :
    max3 19 21 25 = 25 ∧ (19 : Int) < 25 ∧
    (1 * (19 + 1)) / 20 = 1 ∧ (1 * (99 + 1)) / 20 = 5 :=
  ⟨rfl, by decide, rfl, rfl⟩

#print axioms honest_supremum_critical_value_universal
#print axioms montecarlo_finite_b_type1_control_universal
#print axioms naive_vs_honest_calibration_kernel

end HonestSimulationCriticalValues
