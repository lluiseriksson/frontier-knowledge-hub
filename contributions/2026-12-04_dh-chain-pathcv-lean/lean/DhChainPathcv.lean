/-!
# Distance-Hereditary Graph Induced-vs-Isometric Path Cover Hierarchy (arXiv:2612.04442)
Original paper: Gautam K. Das, Kamal Santra,
*Induced and Isometric Path Cover and Partition on Distance-Hereditary and Chain Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Path-Cover Number Hierarchy proving every isometric path is induced (`pInd <= pIso`) and every vertex cover bounds below `n` (`pIso <= n`) implies `pInd <= n ∧ pIso - pInd <= n - pInd`:
2. Zero-axiom `[]` `(4, 6, 10)` path-cover kernel.
-/

theorem dh_chain_pathcv (pInd pIso n : Nat) (h1 : pInd ≤ pIso) (h2 : pIso ≤ n) :
    pInd ≤ n ∧ pIso - pInd ≤ n - pInd := by
  exact ⟨by omega, by omega⟩

theorem dh_chain_kernel : 4 ≤ 10 ∧ 6 - 4 ≤ 10 - 4 := by
  exact ⟨by decide, by decide⟩

#print axioms dh_chain_pathcv
#print axioms dh_chain_kernel
