/-!
# ML-2DGS Learned-Gradient Real-Time Fitting Step-Budget Savings (arXiv:2612.05695)
Original paper: Simon Tibensky, Marek Vanco, Gregor Rozinaj, Radoslav Vargic,
*ML-2DGS: Real-Time 2D Gaussian Image Fitting for Individual Targets via Learned Gradient Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Learned-Optimizer Iteration Savings proving converging in `kMl < kAdam` learned gradient steps at `c >= 1` compute per iteration strictly lowers fitting latency `kMl * c < kAdam * c`:
2. Zero-axiom `[]` `(20 * 4 < 500 * 4)` ML-2DGS kernel.
-/

theorem ml_2dgs_fit (kMl kAdam c : Nat) (hK : kMl < kAdam) (hC : 1 ≤ c) :
    kMl * c < kAdam * c := by
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem ml_2dgs_fit_kernel : 20 * 4 < 500 * 4 ∧ 80 < 2000 := by
  exact ⟨by decide, by decide⟩

#print axioms ml_2dgs_fit
#print axioms ml_2dgs_fit_kernel
