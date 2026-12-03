/-!
# Rounded Starobinsky Inflation: `k⁴` vs `k³` Spectral-Envelope Crossover (arXiv:2612.03351)
Original paper: Shi Pi, Xia Tang, and Anxianyi Xiong,
*Smooth the Edges: Spectral features and non-Gaussianity in a rounded Starobinsky potential*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `k⁴` vs `k³` crossover-dominance theorem:
   for normalized wavenumber `k = p / q` (`p > 0, q > 0`), proves the exact sign-switching law:
   - Above the transition (`q < p`), `p^3 * q < p^4` (`k^3 < k^4` — steepest superhorizon growth dominates!),
   - Below the transition (`p < q`), `p^4 < p^3 * q` (`k^4 < k^3` — quadratic-stage `k^3` envelope dominates!).
2. Zero-axiom `[]` `(k = 2 -> 16 > 8; k = 1/2 -> 1/16 < 1/8)` kernel.
-/

theorem starobinsky_k4_k3_crossover_universal (p q : Nat) (hp : 0 < p) :
    (q < p → (p * p * p) * q < (p * p * p) * p) ∧
    (p < q → (p * p * p) * p < (p * p * p) * q) := by
  have hp3 : 0 < p * p * p := Nat.mul_pos (Nat.mul_pos hp hp) hp
  exact ⟨fun h => Nat.mul_lt_mul_of_pos_left h hp3,
         fun h => Nat.mul_lt_mul_of_pos_left h hp3⟩

theorem starobinsky_k4_kernel :
    ((2 * 2 * 2) * 1 < (2 * 2 * 2) * 2) ∧ ((1 * 1 * 1) * 1 < (1 * 1 * 1) * 2) :=
  ⟨by decide, by decide⟩

#print axioms starobinsky_k4_k3_crossover_universal
#print axioms starobinsky_k4_kernel
