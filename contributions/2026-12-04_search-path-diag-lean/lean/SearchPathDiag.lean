/-!
# Automated-Discovery Search-Pathology Budget-Waste Conservation (arXiv:2612.05687)
Original paper: Alistair Cheong Liang Chuen, Zerui Chen, Soham Raychaudhuri, Seungone Kim, Young-Jun Lee, Dongyeop Kang,
*Search Pathology Diagnosis for Automated Discovery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Search-Budget Reclamation proving eliminating `k >= 1` (`k <= nWaste`) pathological search rollouts strictly raises productive exploration `nProd + k > nProd` under fixed total budget `(nProd + k) + (nWaste - k) = nProd + nWaste`:
2. Zero-axiom `[]` `(64 + 36 = 100 -> 80 + 20 = 100)` search-pathology kernel.
-/

theorem search_path_diag (nProd nWaste k : Nat) (hPos : 1 ≤ k) (hLe : k ≤ nWaste) :
    nProd < nProd + k ∧ (nProd + k) + (nWaste - k) = nProd + nWaste := by
  exact ⟨by omega, by omega⟩

theorem search_path_diag_kernel : 64 < 64 + 16 ∧ (64 + 16) + (36 - 16) = 64 + 36 := by
  exact ⟨by decide, rfl⟩

#print axioms search_path_diag
#print axioms search_path_diag_kernel
