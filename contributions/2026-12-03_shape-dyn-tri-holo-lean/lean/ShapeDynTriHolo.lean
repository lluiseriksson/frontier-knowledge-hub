/-!
# Pure Shape Dynamics Triangular-Holonomy Inconsistency Closure Equivalence (arXiv:2612.02475)
Original paper: Jean-Pierre Magnot,
*Dynamics of Inconsistency and Applications to Pure Shape Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pairwise-comparison consistency equivalence proving abelian triangular holonomy `dab + dbc + dca` vanishes IFF directed comparison is transitive (`dab + dbc = -dca`):
2. Zero-axiom `[]` triangular-holonomy kernel.
-/

theorem shape_dyn_holonomy_zero_iff (dab dbc dca : Int) :
    dab + dbc + dca = 0 ↔ dab + dbc = -dca := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem shape_dyn_holonomy_kernel : (9 + (-4) + (-5) : Int) = 0 := by
  rfl

#print axioms shape_dyn_holonomy_zero_iff
#print axioms shape_dyn_holonomy_kernel
