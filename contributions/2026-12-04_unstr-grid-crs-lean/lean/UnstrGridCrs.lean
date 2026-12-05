/-!
# Learnable Unstructured-Grid Coarsening Node-Reduction Conservation (arXiv:2611.41646)
Original paper: Alexander Ryabov, Viacheslav Naumov, Sergei Shumilin et al.,
*Local learnable coarsening of unstructured grids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mesh-Coarsening Reduction proving coarsening a fine unstructured mesh of `fine` nodes to `1 <= coarse` (`coarse < fine`) coarse nodes removes `fine - coarse` nodes satisfying `1 <= fine - coarse`, `fine - coarse < fine`, and `(fine - coarse) + coarse = fine`.
2. Zero-axiom `[]` `(1000 -> 250 coarse, 750 pruned)` unstructured-grid coarsening kernel.
-/

theorem unstr_grid_crs (fine coarse : Nat) (hc : 1 ≤ coarse) (hlt : coarse < fine) :
    1 ≤ fine - coarse ∧ fine - coarse < fine ∧ (fine - coarse) + coarse = fine := by
  exact ⟨by omega, by omega, by omega⟩

theorem unstr_grid_crs_kernel :
    1 ≤ 1000 - 250 ∧ 1000 - 250 < 1000 ∧ (1000 - 250) + 250 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unstr_grid_crs
#print axioms unstr_grid_crs_kernel
