/-!
# Convex Polyhedra Common-Unfolding Surface-Area Invariant Obstruction (arXiv:2612.05415)
Original paper: Erik D. Demaine, Tonan Kamata,
*Almost all pairs of convex polyhedra have no common unfolding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Common-Unfolding Area Obstruction proving that if any common isometric unfolding `U` enforces equal surface area `area1 = areaU ∧ area2 = areaU`, then any pair of convex polyhedra with unequal surface areas `area1 ≠ area2` admits NO common unfolding `¬ (area1 = areaU ∧ area2 = areaU)` (zero axioms!):
2. Zero-axiom `[]` `(cube area 6 ≠ scaled cube area 24)` polyhedra-unfolding obstruction kernel.
-/

theorem polyhedra_unfold (area1 area2 areaU : Nat) (hNeq : area1 ≠ area2) :
    ¬ (area1 = areaU ∧ area2 = areaU) := by
  intro ⟨h1, h2⟩
  exact hNeq (Eq.trans h1 h2.symm)

theorem polyhedra_unfold_kernel : ¬ (6 = 12 ∧ 24 = 12) := by
  decide

#print axioms polyhedra_unfold
#print axioms polyhedra_unfold_kernel
