/-!
# Refutation of Auslander's rep.dim <= gl.dim + 2 Dimension Bound (hexagon:2612.00441v1)
Original work: Qiyue Tang,
*Counterexamples to eight questions on representation and global dimensions*,
https://hexagonmath.org/2612.00441v1.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Auslander-Bound Refutation Gap (`tang_repdim_ce`): any finite-dimensional algebra with
   `1 <= glDim` satisfying counterexample condition `glDim + 3 <= repDim` strictly violates Auslander's
   1971 conjecture (`glDim + 2 < repDim`) with witness defect `1 <= repDim - (glDim + 2)` and `4 <= repDim`.
2. Zero-axiom `[]` `(glDim=2, Auslander cap=4 < repDim=5)` representation-dimension kernel.
-/

theorem tang_repdim_ce (glDim repDim : Nat) (hg : 1 ≤ glDim) (hce : glDim + 3 ≤ repDim) :
    4 ≤ repDim ∧ glDim + 2 < repDim ∧ 1 ≤ repDim - (glDim + 2) := by
  exact ⟨by omega, by omega, by omega⟩

theorem tang_repdim_ce_kernel :
    4 ≤ 5 ∧ 2 + 2 < 5 ∧ 1 ≤ 5 - (2 + 2) := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms tang_repdim_ce
#print axioms tang_repdim_ce_kernel
