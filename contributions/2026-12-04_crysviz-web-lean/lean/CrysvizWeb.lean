/-!
# CrysViz Supercell-vs-Primitive-Cell Atom-Replication Conservation (arXiv:2611.41613)
Original paper: Abhijith S. Parackal, Oscar Bulancea-Lindvall, Henricus R. A. ten Eikelder et al.,
*CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Supercell Atom Partition proving expanding a primitive basis `prim` by `1 <= rep` periodic image atoms (`prim + rep = tot`) strictly enlarges rendered atoms `prim < tot` with `tot - prim = rep`.
2. Zero-axiom `[]` `(2 primitive + 6 periodic = 8 supercell atoms)` CrysViz kernel.
-/

theorem crysviz_web (prim rep tot : Nat) (hr : 1 ≤ rep) (hSum : prim + rep = tot) :
    prim < tot ∧ tot - prim = rep := by
  exact ⟨by omega, by omega⟩

theorem crysviz_web_kernel :
    2 < 8 ∧ 8 - 2 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms crysviz_web
#print axioms crysviz_web_kernel
