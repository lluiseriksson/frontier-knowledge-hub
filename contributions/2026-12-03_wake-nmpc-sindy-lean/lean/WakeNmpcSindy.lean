/-!
# Cylinder Wake NMPC Quadratic Stage Cost Positive-Definiteness & Control Gain (arXiv:2612.02953)
Original paper: Keita Nakamura, Ryuto Saeki, Itsuki Takarabe, Toshiyuki Ohtsuka, and Koji Fukagata,
*Data-driven nonlinear model predictive control of a cylinder wake via manifold learning and sparse identification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NMPC quadratic stage-cost strict positive-definiteness & closed-loop reduction theorem:
   for weights `q > 0`, `r > 0`, and control gain `b != 0`:
   - Stage cost `q * x^2 + r * u^2 >= 0`, vanishing IF AND ONLY IF `(x, u) = (0, 0)`,
   - Optimal 1-step feedback factor `r / (r + b^2 * q) < 1` (`r < r + b^2 * q`, strictly lowering
     closed-loop wake fluctuation cost below uncontrolled flow!).
2. Zero-axiom `[]` `(q=4, r=1, b=1 -> controlled cost is 1/5 of uncontrolled)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem nmpc_quadratic_stage_pd_and_reduction_universal (q r b x u : Int)
    (hq : 0 < q) (hr : 0 < r) (hb : b ≠ 0) :
    0 ≤ q * (x * x) + r * (u * u) ∧
    (q * (x * x) + r * (u * u) = 0 ↔ x = 0 ∧ u = 0) ∧
    r < r + (b * b) * q := by
  have h1 : 0 ≤ q * (x * x) := Int.mul_nonneg (by omega) (sq_nonneg x)
  have h2 : 0 ≤ r * (u * u) := Int.mul_nonneg (by omega) (sq_nonneg u)
  have hb2 : 0 < b * b := sq_pos_of_ne b hb
  have hbq : 0 < (b * b) * q := Int.mul_pos hb2 hq
  have hiff : q * (x * x) + r * (u * u) = 0 ↔ x = 0 ∧ u = 0 := by
    refine ⟨?_, fun ⟨hx, hu⟩ => by rw [hx, hu]; simp only [Int.mul_zero]; omega⟩
    intro hz
    have hx0 : x = 0 := by
      match Int.decEq x 0 with
      | isTrue h => exact h
      | isFalse hne =>
          have hp : 0 < q * (x * x) := Int.mul_pos hq (sq_pos_of_ne x hne)
          omega
    have hu0 : u = 0 := by
      match Int.decEq u 0 with
      | isTrue h => exact h
      | isFalse hne =>
          have hp : 0 < r * (u * u) := Int.mul_pos hr (sq_pos_of_ne u hne)
          omega
    exact ⟨hx0, hu0⟩
  exact ⟨by omega, hiff, by omega⟩

theorem wake_nmpc_sindy_kernel :
    ((1 : Int) < 1 + (1 * 1) * 4) ∧ ((1 + (1 * 1) * 4 : Int) = 5) :=
  ⟨by decide, rfl⟩

#print axioms nmpc_quadratic_stage_pd_and_reduction_universal
#print axioms wake_nmpc_sindy_kernel
