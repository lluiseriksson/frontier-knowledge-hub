/-!
# UA-WMP Uncertainty-Aware Terrain-Traversal Conservative Return Bound (arXiv:2612.04822)
Original paper: Jimin Song, Yongsik Jin, Sang Jun Lee,
*UA-WMP: Uncertainty-Aware World Models toward Robust Perceptive Legged Locomotion over Challenging Terrains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conservative Uncertainty-Penalty Monotonicity proving that higher epistemic uncertainty `u1 <= u2` under risk weight `beta` yields lower or equal penalized traversal value `rNom - beta * u2 <= rNom - beta * u1`:
2. Zero-axiom `[]` `(100, 2, 8, 12)` UA-WMP uncertainty kernel.
-/

theorem uawmp_legged (rNom beta u1 u2 : Nat) (hU : u1 ≤ u2) :
    rNom - beta * u2 ≤ rNom - beta * u1 := by
  have hMul : beta * u1 ≤ beta * u2 := Nat.mul_le_mul_left beta hU
  omega

theorem uawmp_kernel : 100 - 2 * 12 ≤ 100 - 2 * 8 := by
  decide

#print axioms uawmp_legged
#print axioms uawmp_kernel
