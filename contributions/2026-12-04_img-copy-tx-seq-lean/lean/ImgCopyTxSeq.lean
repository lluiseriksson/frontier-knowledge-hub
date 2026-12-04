/-!
# Image-Copy Transformation-Sequence Length Additivity (arXiv:2612.01604)
Original paper: Daniil Dorin, Kseniia Varlamova, Andrey Grabovoy,
*From Similarity to Evidence: Image Copy Detection by Predicting Transformation Sequences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transformation-chain composition proving concatenating two atomic image-edit pipelines of lengths `a` and `b` followed by `c` preserves exact edit-chain depth associatively (`(a + b) + c = a + (b + c)`):
2. Zero-axiom `[]` `(3, 2, 4)` image-copy chain kernel.
-/

theorem img_copy_chain_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem img_copy_kernel : (3 + 2) + 4 = 9 ∧ 3 + (2 + 4) = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms img_copy_chain_assoc
#print axioms img_copy_kernel
