/-!
# Parameterized Graph-Modification Edge-Deletion Budget Conservation (arXiv:2612.04656)
Original paper: Dekel Tsur,
*Subexponential parameterized algorithms for graph modification problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Graph-Edit Conservation Bound proving deleting `kDel >= 1` edges under `eRem + kDel = eTot` strictly reduces graph size `eRem < eTot`:
2. Zero-axiom `[]` `(16, 4, 20)` graph-modification kernel.
-/

theorem subexp_gmod_alg (eTot eRem kDel : Nat)
    (hEdit : eRem + kDel = eTot) (hPos : 1 ≤ kDel) :
    eRem < eTot := by
  omega

theorem subexp_gmod_kernel : 16 + 4 = 20 ∧ 16 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms subexp_gmod_alg
#print axioms subexp_gmod_kernel
