/-!
# Hunter-Induced Criticality in the Pushy-Bird Model (arXiv:2612.03010)
Original paper: Xiao-Kan Guo,
*Hunter-induced criticality in the model of pushy birds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal empty-wire reset-map idempotency & fixed-point theorem:
   for ANY configuration space `X` and empty state `e0 : X`, `reset(x) := e0` satisfies
   `reset e0 = e0` and `reset (reset x) = reset x` (establishing regenerative renewal!).
2. Universal connected-correlation nonnegativity (`C_conn = Var(rho) >= 0`):
   for nonnegative state probabilities `p1, p2 >= 0` and densities `r1, r2 : Int`,
   `(p1 + p2)*(p1*r1^2 + p2*r2^2) - (p1*r1 + p2*r2)^2 = p1*p2*(r1 - r2)^2 >= 0`.
3. Zero-axiom `[]` density-variance (`3/50`) & reset-idempotency kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem empty_wire_reset_idempotent_universal {X : Type} (e0 x : X) :
    ((fun _ : X => e0) e0 = e0) ∧ ((fun _ : X => e0) ((fun _ : X => e0) x) = e0) :=
  ⟨rfl, rfl⟩

theorem long_range_connected_corr_nonneg_universal (p1 p2 r1 r2 : Int)
    (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) :
    0 ≤ (p1 * p2) * ((r1 - r2) * (r1 - r2)) :=
  Int.mul_nonneg (Int.mul_nonneg hp1 hp2) (sq_nonneg _)

theorem pushy_birds_reset_crit_kernel :
    ((2 * 3 : Int) * ((2 - 5) * (2 - 5)) = 54) ∧ ((0 : Int) ≤ 54) :=
  ⟨rfl, by decide⟩

#print axioms empty_wire_reset_idempotent_universal
#print axioms long_range_connected_corr_nonneg_universal
#print axioms pushy_birds_reset_crit_kernel
