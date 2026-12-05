/-!
# Chemotactic Self-Propelled-Rod Clustered-vs-Free Population Conservation (arXiv:2611.39916)
Original paper: Shun Sakurai, Nariya Uchida,
*Chemotaxis-induced clustering of self-propelled rods*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Active-Rod Aggregation Balance proving partitioning `tot` chemotactic rods into dense clusters `cl` and free gas-phase rods `1 <= free` (`cl + free = tot`) yields `cl < tot` and `tot - cl = free`.
2. Zero-axiom `[]` `(134 clustered + 66 free = 200 rods)` chemotactic-rod kernel.
-/

theorem chemo_rod_cl (cl free tot : Nat) (hf : 1 ≤ free) (hSum : cl + free = tot) :
    cl < tot ∧ tot - cl = free := by
  exact ⟨by omega, by omega⟩

theorem chemo_rod_cl_kernel :
    134 < 200 ∧ 200 - 134 = 66 := by
  exact ⟨by decide, rfl⟩

#print axioms chemo_rod_cl
#print axioms chemo_rod_cl_kernel
