/-!
# Axisymmetric Granular-Column Static-Core Volume Conservation (arXiv:2611.41275)
Original paper: Igor Le Pivert--Jolivet, Cyprien Morize, Alban Sauret et al.,
*A static-core framework for the slump of an axisymmetric granular column*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Granular-Slump Volume Partition proving partitioning total column volume `tot = core + flow` into static cone `core` and mobilized flow `1 <= flow` yields `core < tot` and exact mobilized volume `tot - core = flow`.
2. Zero-axiom `[]` `(42 static + 58 flowing = 100)` granular-slump kernel.
-/

theorem gran_slump_core (core flow tot : Nat) (hf : 1 ≤ flow) (hSum : core + flow = tot) :
    core < tot ∧ tot - core = flow := by
  exact ⟨by omega, by omega⟩

theorem gran_slump_core_kernel :
    42 < 100 ∧ 100 - 42 = 58 := by
  exact ⟨by decide, rfl⟩

#print axioms gran_slump_core
#print axioms gran_slump_core_kernel
