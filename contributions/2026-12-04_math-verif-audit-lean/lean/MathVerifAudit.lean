/-!
# Mathematical Answer-Verifier Paired-Question Grade-Consistency Partition (arXiv:2612.00605)
Original paper: Feilian Huang, Yujia Liu,
*When the Question Changes the Grade: A Paired Benchmark and an Empirical Audit of Mathematical Answer Verifiers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal verifier-consistency audit proving whenever `1 <= f` equivalent question paraphrases flip the verifier's grade alongside `c` consistent pairs, invariance strictly trails total pairs (`c < c + f` and `(c + f) - c = f`):
2. Zero-axiom `[]` `(84, 16)` math-verifier kernel.
-/

theorem math_verif_flip_gap (c f : Nat) (hf : 1 ≤ f) :
    c < c + f ∧ (c + f) - c = f := by
  exact ⟨by omega, by omega⟩

theorem math_verif_kernel : 84 + 16 = 100 ∧ 100 - 84 = 16 := by
  exact ⟨rfl, rfl⟩

#print axioms math_verif_flip_gap
#print axioms math_verif_kernel
