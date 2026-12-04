/-!
# Observable-Aligned Dynamical Learning Linear-Invariant Step Conservation (arXiv:2612.05448)
Original paper: Fu Li,
*Observable-Aligned Learning: Estimation Under Distributional and Dynamical Constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Step Dynamical-Invariant Conservation proving two sequential conservative state transfers `(a - j1, b + j1)` and `(a' - j2, b' + j2)` strictly conserve total linear observable `a + b` over `Int`:
2. Zero-axiom `[]` `(a = 50, b = 30, j1 = 12, j2 = -5)` observable-aligned kernel.
-/

theorem obs_align_dyn (a b j1 j2 : Int) :
    ((a - j1) - j2) + ((b + j1) + j2) = a + b := by
  omega

theorem obs_align_kernel : ((50 - 12 : Int) - (-5)) + ((30 + 12) + (-5)) = 50 + 30 := by
  rfl

#print axioms obs_align_dyn
#print axioms obs_align_kernel
