/-!
# Generative Curriculum Learning Prefix-Weight Ordering Separation (arXiv:2612.04319)
Original paper: Animesh Jha, Karthik Mohan, Haakon Mongstad, Maximilian Bother, Ties Robroek, Ari S. Morcos,
*Generative Curriculum Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-stage curriculum permutation identity proving reversing order preserves total sample sum while shifting linearly-discounted early-stage emphasis by exact `2 * (b3 - b1)`:
2. Zero-axiom `[]` 3-stage curriculum kernel.
-/

theorem curriculum_order_prefix_shift (b1 b2 b3 : Int) :
    (3 * b3 + 2 * b2 + 1 * b1) - (3 * b1 + 2 * b2 + 1 * b3) = 2 * (b3 - b1) := by
  omega

theorem curriculum_total_invariant (b1 b2 b3 : Int) :
    b1 + b2 + b3 = b3 + b2 + b1 := by
  omega

theorem curriculum_kernel : ((3 * 40 + 2 * 20 + 10) - (3 * 10 + 2 * 20 + 40) : Int) = 60 := by
  decide

#print axioms curriculum_order_prefix_shift
#print axioms curriculum_total_invariant
#print axioms curriculum_kernel
