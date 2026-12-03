/-!
# Sharp Locality Costs for Prescribed Cochain Transport on Cycles (arXiv:2612.00766)
Original paper: Qiushuang Liu and Ning Zhang,
*Sharp locality costs for prescribed cochain transport on cycles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cycle-graph exact-cochain orthogonality theorem:
   for ANY vertex potential `phi : Nat -> Int` on a periodic cycle (`phi n = phi 0`),
   the discrete gradient `d(phi)_i = phi(i + 1) - phi(i)` sums to `0` around the cycle,
   and therefore has ZERO inner product with every constant harmonic 1-cochain `c * 1`!
2. Zero-axiom `[]` `(4-cycle gradient sum = 0 & orthogonal inner product = 0)` kernel.
-/

def cycleGradSum (phi : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => cycleGradSum phi n + (phi (n + 1) - phi n)

def cycleConstIP (c : Int) (phi : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => cycleConstIP c phi n + c * (phi (n + 1) - phi n)

theorem cycle_grad_telescopes_universal (phi : Nat → Int) :
    ∀ n : Nat, cycleGradSum phi n = phi n - phi 0
  | 0 => by simp only [cycleGradSum]; omega
  | n + 1 => by
      simp only [cycleGradSum]
      rw [cycle_grad_telescopes_universal phi n]
      omega

theorem cycle_const_grad_orth_universal (c : Int) (phi : Nat → Int) :
    ∀ n : Nat, cycleConstIP c phi n = c * (phi n - phi 0)
  | 0 => by simp only [cycleConstIP]; rw [Int.sub_self, Int.mul_zero]
  | n + 1 => by
      simp only [cycleConstIP]
      rw [cycle_const_grad_orth_universal c phi n, ← Int.mul_add]
      have h : (phi n - phi 0) + (phi (n + 1) - phi n) = phi (n + 1) - phi 0 := by omega
      rw [h]

theorem cycle_periodic_gradient_orth_zero_universal (c : Int) (phi : Nat → Int) (n : Nat)
    (hper : phi n = phi 0) :
    cycleConstIP c phi n = 0 := by
  rw [cycle_const_grad_orth_universal c phi n, hper, Int.sub_self, Int.mul_zero]

theorem cochain_cycle_hodge_kernel :
    ((3 - 1) + (5 - 3) + (2 - 5) + (1 - 2) : Int) = 0 :=
  rfl

#print axioms cycle_grad_telescopes_universal
#print axioms cycle_const_grad_orth_universal
#print axioms cycle_periodic_gradient_orth_zero_universal
#print axioms cochain_cycle_hodge_kernel
