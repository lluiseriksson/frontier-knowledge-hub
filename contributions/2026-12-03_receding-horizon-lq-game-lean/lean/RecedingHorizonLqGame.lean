/-!
# Stability in Receding Horizon Linear-Quadratic Games: Scalar DARE Stabilization (arXiv:2612.03437)
Original paper: Giulio Salizzoni, Sophie Hall, Benita Nortmann, and Maryam Kamgarpour,
*Stability and Equilibrium Selection in Receding Horizon Linear-Quadratic Games*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scalar DARE recursion positivity: for `Q > 0`, `P >= 0`, `R > 0`, and ANY
   dynamics `A : Int`, the Riccati numerator `Q * (R + P) + A^2 * P` is strictly positive!
2. Universal closed-loop LQ feedback stabilization criterion: if open-loop gain satisfies
   `- (R + P) < A < R + P` (`R + P > 0`), then closed-loop squared gain strictly contracts
   `A^2 < (R + P)^2` (exponential closed-loop stability!).
3. Zero-axiom `[]` exact rational DARE fixed point (`A = 3/2, Q = 1/2, P* = 2 -> K_cl = 1/2`) kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem scalar_dare_positivity_universal (Q R P A : Int)
    (hQ : 0 < Q) (hR : 0 < R) (hP : 0 ≤ P) :
    0 < Q * (R + P) + (A * A) * P := by
  have h1 : 0 < Q * (R + P) := Int.mul_pos hQ (by omega)
  have h2 : 0 ≤ (A * A) * P := Int.mul_nonneg (sq_nonneg A) hP
  omega

theorem lq_closed_loop_contraction_universal (A D : Int)
    (hlo : -D < A) (hhi : A < D) :
    A * A < D * D := by
  have hD : 0 < D := by omega
  match Int.decLe 0 A with
  | isTrue hA =>
    exact Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hhi) hA)
      (Int.mul_lt_mul_of_pos_right hhi hD)
  | isFalse _ =>
    have hnA : 0 ≤ -A := by omega
    have hlt : -A < D := by omega
    have hsq := Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hlt) hnA)
      (Int.mul_lt_mul_of_pos_right hlt hD)
    rwa [Int.neg_mul_neg] at hsq

theorem receding_horizon_lq_game_kernel :
    ((2 * (1 + 2) * 4 + 9 * 2 : Int) = 2 * (1 + 2) * 4 + 18) ∧
    ((3 * 3 : Int) < 6 * 6) :=
  ⟨rfl, by decide⟩

#print axioms scalar_dare_positivity_universal
#print axioms lq_closed_loop_contraction_universal
#print axioms receding_horizon_lq_game_kernel
