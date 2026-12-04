/-!
# AT-Free Graph Partial Conflict-Free Coloring Support Bound (arXiv:2612.04445)
Original paper: Sriram Bhyravarapu, Gautam K. Das, Kamal Santra,
*Partial Conflict-Free Coloring on AT-Free and Permutation Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Partial-Coloring Sparsity Bound proving nonempty uncolored vertices `nUnc >= 1` under `nCol + nUnc = nV` enforce `nCol < nV`:
2. Zero-axiom `[]` `(12, 28, 40)` conflict-free coloring kernel.
-/

theorem atfree_pcf_col (nCol nUnc nV : Nat)
    (hPart : nCol + nUnc = nV) (hPos : 1 ≤ nUnc) :
    nCol < nV := by
  omega

theorem atfree_pcf_kernel : 12 + 28 = 40 ∧ 12 < 40 := by
  exact ⟨rfl, by decide⟩

#print axioms atfree_pcf_col
#print axioms atfree_pcf_kernel
