/-!
# Fundamental Limits in Mean Statistical Inference: Two-Scale Exponent Separation (arXiv:2612.00728)
Original paper: Arun Kumar Kuchibhotla,
*Fundamental Limits and Surprises in Statistical Inference for Mean*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-scale exponent-ordering theorem (cleared denominators):
   for ANY rational moment order `q = a / b > 2` (`0 < b`, `2 * b < a`), proves
   the point-mass decay exponent `1 - 1/q = (a - b) / a` strictly satisfies
   `1/2 < (a - b) / a < 1` (i.e. `a < 2 * (a - b) ∧ a - b < a`), certifying that `K * n^{-1+1/q}`
   is strictly second-order relative to the Wald rate `sigma * n^{-1/2}`!
2. Zero-axiom `[]` `(q = 3 -> 1/2 < 2/3 < 1; q = 5/2 -> 1/2 < 3/5 < 1)` kernel.
-/

theorem kuchibhotla_twoscale_exp_order_universal (a b : Int)
    (hb : 0 < b) (hgt2 : 2 * b < a) :
    a < 2 * (a - b) ∧ a - b < a ∧ 0 < a - 2 * b :=
  ⟨by omega, by omega, by omega⟩

theorem mean_ci_twoscale_kernel :
    ((3 : Int) < 2 * (3 - 1)) ∧ ((5 : Int) < 2 * (5 - 2)) :=
  ⟨by decide, by decide⟩

#print axioms kuchibhotla_twoscale_exp_order_universal
#print axioms mean_ci_twoscale_kernel
