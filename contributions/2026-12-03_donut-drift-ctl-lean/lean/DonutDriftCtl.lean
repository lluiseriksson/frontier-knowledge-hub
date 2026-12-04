/-!
# Donut-Drift High-Sideslip Stabilization Quadratic Lyapunov Nonnegativity (arXiv:2612.02389)
Original paper: Miroslav Krstic,
*Donut-Drift Stabilization: A Benchmark in Nonlinear Control of High-Sideslip Driving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constructive Lyapunov nonnegativity proving quadratic sideslip tracking energy `(b - bStar) * (b - bStar)` is everywhere `>= 0` on `Int` without `Classical.choice`:
2. Zero-axiom `[]` `(20, 35)`-deg donut-drift kernel.
-/

theorem donut_drift_lyap_nonneg (b bStar : Int) :
    0 ≤ (b - bStar) * (b - bStar) := by
  cases h : (b - bStar) with
  | ofNat n =>
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    show 0 ≤ Int.negSucc n * Int.negSucc n
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg _

theorem donut_drift_kernel : ((20 - 35) * (20 - 35) : Int) = 225 := by
  rfl

#print axioms donut_drift_lyap_nonneg
#print axioms donut_drift_kernel
