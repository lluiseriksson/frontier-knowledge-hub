/-!
# Diachronic Polysemy Replicator Simplex Conservation (arXiv:2612.04264)
Original paper: Michal Olbrich, Andreas Baumann,
*This Is Not a Competition: Modeling Interactions Between Word Senses in a Diachronic Polysemy Dataset Using Replicator Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal zero-sum replicator simplex conservation (`x1*(S*f1 - F) + x2*(S*f2 - F) = 0` for `S = x1 + x2`, `F = x1*f1 + x2*f2`) and exact pairwise selection drift factorization `x1 * x2 * (f1 - f2)`:
2. Zero-axiom `[]` word-sense replicator kernel.
-/

theorem replicator_simplex_conservation (x1 x2 f1 f2 : Int) :
    x1 * ((x1 + x2) * f1 - (x1 * f1 + x2 * f2)) +
    x2 * ((x1 + x2) * f2 - (x1 * f1 + x2 * f2)) = 0 := by
  rw [Int.add_mul, Int.add_mul, Int.mul_sub, Int.mul_sub,
      Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have h1 : x1 * (x2 * f1) = x2 * (x1 * f1) := by rw [Int.mul_left_comm]
  have h2 : x1 * (x2 * f2) = x2 * (x1 * f2) := by rw [Int.mul_left_comm]
  omega

theorem replicator_pairwise_drift (x1 x2 f1 f2 : Int) :
    x1 * ((x1 + x2) * f1 - (x1 * f1 + x2 * f2)) = x1 * (x2 * (f1 - f2)) := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_add, Int.mul_add, Int.mul_sub]
  omega

theorem replicator_kernel :
    ((3 * ((3 + 7) * 5 - (3 * 5 + 7 * 4)) + 7 * ((3 + 7) * 4 - (3 * 5 + 7 * 4))) : Int) = 0 := by
  decide

#print axioms replicator_simplex_conservation
#print axioms replicator_pairwise_drift
#print axioms replicator_kernel
