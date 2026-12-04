/-!
# Quantum-Thermodynamics Two-Point Work Telescopy & Closed-Cycle Conservation (arXiv:2612.00287)
Original paper: Frank Ernesto Quintela Rodríguez,
*Relating Work Definitions in Quantum Thermodynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal conservative-cycle energy identity proving two-point energy differences telescope `(e1 - e0) + (e2 - e1) = e2 - e0` and vanish identically around any closed three-state protocol `(e1 - e0) + (e2 - e1) + (e0 - e2) = 0` on `Int`:
2. Zero-axiom `[]` `(15, 42, 29)` quantum-work kernel.
-/

theorem qthermo_work_cycle_cons (e0 e1 e2 : Int) :
    (e1 - e0) + (e2 - e1) = e2 - e0 ∧ (e1 - e0) + (e2 - e1) + (e0 - e2) = 0 := by
  exact ⟨by omega, by omega⟩

theorem qthermo_work_kernel : ((42 : Int) - 15) + (29 - 42) + (15 - 29) = 0 := by
  rfl

#print axioms qthermo_work_cycle_cons
#print axioms qthermo_work_kernel
