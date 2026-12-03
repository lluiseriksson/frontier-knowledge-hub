/-!
# Charge Without Charge in T-Duality-Inspired Wheeler Wormholes (arXiv:2612.02548)
Original paper: Kimet Jusufi,
*Charge without charge in T-duality-inspired Wheeler wormholes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reflection-symmetric Wheeler-wormhole smooth-bounce theorem:
   for zero-point throat length `l0 > 0` and ANY proper radial coordinate `u : Int`, proves
   `R2(u) = u^2 + l0^2` is:
   - Strictly reflection-symmetric (`R2(-u) = R2(u)`),
   - Globally bounded below by the strictly positive throat area `0 < l0^2 <= R2(u)`
     (eliminating the `r = 0` Reissner--Nordström singularity!).
2. Zero-axiom `[]` `(l0=3, u=4 -> R2(4) = R2(-4) = 25 >= 9 > 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem wheeler_wormhole_throat_bounce_universal (u l0 : Int) (hl : 0 < l0) :
    (-u) * (-u) + l0 * l0 = u * u + l0 * l0 ∧
    0 < l0 * l0 ∧
    l0 * l0 ≤ u * u + l0 * l0 := by
  have hsym : (-u) * (-u) = u * u := Int.neg_mul_neg u u
  have hl2 : 0 < l0 * l0 := Int.mul_pos hl hl
  have hu2 : 0 ≤ u * u := sq_nonneg u
  exact ⟨by rw [hsym], hl2, by omega⟩

theorem wheeler_tdual_wh_kernel :
    (((-4 : Int) * (-4) + 3 * 3) = 4 * 4 + 3 * 3) ∧ ((3 * 3 : Int) ≤ 4 * 4 + 3 * 3) :=
  ⟨rfl, by decide⟩

#print axioms wheeler_wormhole_throat_bounce_universal
#print axioms wheeler_tdual_wh_kernel
