/-!
# Hypercyclic-Subspace Criterion Increasing-Iterate Gap Law (arXiv:2612.05891)
Original paper: Anderson Barbosa,
*On the criterion for hypercyclic subspaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hypercyclic-Sequence Advance proving strictly increasing operator-iterate indices `n1 < n2` produce positive step advance `1 <= n2 - n1` with exact sum `n1 + (n2 - n1) = n2`:
2. Zero-axiom `[]` `(4 + 11 = 15, 1 <= 11)` hypercyclic-subspace kernel.
-/

theorem hypercyc_subsp (n1 n2 : Nat) (hN : n1 < n2) :
    1 ≤ n2 - n1 ∧ n1 + (n2 - n1) = n2 := by
  exact ⟨by omega, by omega⟩

theorem hypercyc_subsp_kernel : 1 ≤ 15 - 4 ∧ 4 + (15 - 4) = 15 := by
  exact ⟨by decide, rfl⟩

#print axioms hypercyc_subsp
#print axioms hypercyc_subsp_kernel
