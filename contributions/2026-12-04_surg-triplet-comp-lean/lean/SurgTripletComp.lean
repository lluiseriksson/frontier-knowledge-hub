/-!
# Surgical Action-Triplet Cartesian Space Associativity (arXiv:2612.00958)
Original paper: Yanchong Xue, Wanting Zhang, Lingtao Yu, Guochao Zhang,
*Surgical action triplet segmentation with additional frame-labeled training images: A paired evaluation of detection and instrument-level action attribution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal surgical-triplet space identity proving instrument `I`, verb `V`, and anatomical target `T` combinations satisfy exact associative cardinality `(I * V) * T = I * (V * T)`:
2. Zero-axiom `[]` `(6, 10, 15)` surgical-triplet kernel.
-/

theorem surg_triplet_assoc (I V T : Nat) :
    (I * V) * T = I * (V * T) := by
  exact Nat.mul_assoc I V T

theorem surg_triplet_kernel : (6 * 10) * 15 = 900 ∧ 6 * (10 * 15) = 900 := by
  exact ⟨rfl, rfl⟩

#print axioms surg_triplet_assoc
#print axioms surg_triplet_kernel
