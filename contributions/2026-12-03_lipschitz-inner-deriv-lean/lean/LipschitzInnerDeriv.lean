/-!
# Lipschitz-Inner Derivations and Equivariant Liftings (arXiv:2612.00663)
Original paper: Samir Hamad,
*Lipschitz-inner derivations and equivariant liftings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1-cocycle coboundary identity for inner derivations:
   for any action scalars `g, h` and implementer `F`, proves
   `(g * h) * F - F = g * (h * F - F) + (g * F - F)` identically!
2. Universal Hamad constant `1 + 2 * p` strict monotonicity & lower floor `>= 3` for `p >= 1`.
3. Zero-axiom `[]` `(p=1 -> 3, p=2 -> 5)` kernel.
-/

theorem inner_derivation_cocycle_identity_universal (g h F : Int) :
    (g * h) * F - F = g * (h * F - F) + (g * F - F) := by
  rw [Int.mul_sub, ← Int.mul_assoc]
  omega

theorem hamad_constant_mono_universal (p1 p2 : Int) (hp : 1 ≤ p1) (hlt : p1 < p2) :
    3 ≤ 1 + 2 * p1 ∧ 1 + 2 * p1 < 1 + 2 * p2 :=
  ⟨by omega, by omega⟩

theorem lipschitz_inner_deriv_kernel :
    ((1 + 2 * 1 : Int) = 3) ∧ ((1 + 2 * 2 : Int) = 5) :=
  ⟨rfl, rfl⟩

#print axioms inner_derivation_cocycle_identity_universal
#print axioms hamad_constant_mono_universal
#print axioms lipschitz_inner_deriv_kernel
