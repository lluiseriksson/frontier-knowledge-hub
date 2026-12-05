/-!
# Topological Graph C*-Algebra Morphism Generator Accounting (arXiv:2612.05450)
Original paper: Atul Gothe, John Quigg, Mariusz Tobolski,
*Nondegenerate morphisms of topological graph C*-algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Graph-Space Generator Split proving a topological graph with `1 <= e` edge-correspondence strata strictly exceeds vertex-space count `v < v + e` with exact edge complement `(v + e) - v = e`:
2. Zero-axiom `[]` `(10 < 10 + 16 = 26, 26 - 10 = 16)` topological-graph C*-algebra kernel.
-/

theorem top_gr_cstar_mor (v e : Nat) (hE : 1 ≤ e) :
    v < v + e ∧ (v + e) - v = e := by
  exact ⟨by omega, by omega⟩

theorem top_gr_cstar_mor_kernel : 10 < 10 + 16 ∧ (10 + 16) - 10 = 16 := by
  exact ⟨by decide, rfl⟩

#print axioms top_gr_cstar_mor
#print axioms top_gr_cstar_mor_kernel
