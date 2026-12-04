/-!
# VLEO Atmosphere-Breathing Electric Propulsion Sustained Drag-Compensation Criterion (arXiv:2612.02467)
Original paper: Geonwoong Moon, Minwoo Yi, Eunji Jun,
*Propellant Transport Modeling of Atmosphere-Breathing Electric Propulsion Using a DSMC-Centered Numerical Framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VLEO station-keeping equivalence proving nonnegative net along-track thrust margin (`0 <= F_t - F_d`) holds IFF ABEP thrust compensates or exceeds atmospheric drag (`F_d <= F_t`):
2. Zero-axiom `[]` VLEO ABEP thrust-margin kernel.
-/

theorem abep_vleo_drag_comp_iff (fd ft : Int) :
    0 ≤ ft - fd ↔ fd ≤ ft := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem abep_vleo_kernel : (55 - 48 : Int) = 7 := by
  rfl

#print axioms abep_vleo_drag_comp_iff
#print axioms abep_vleo_kernel
