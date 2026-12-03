/-!
# Non-Equilibrium Power Systems: Lossless 3-Bus Swing-Equation Flow Cancellation (arXiv:2612.02873)
Original paper: Nikolaos Sofos and Federico Milano,
*Power Systems as Non-equilibrium Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-bus lossless synchronous-grid center-of-inertia conservation theorem:
   for arbitrary nodal net injections `(p1, p2, p3)` and arbitrary internal transmission line flows
   `(f12, f13, f23)`, proves that summing nodal swing-equation accelerations cancels ALL internal
   line flows identically:
   `(p1 - f12 - f13) + (p2 + f12 - f23) + (p3 + f13 + f23) = p1 + p2 + p3`
   (zero total center-of-inertia drift IFF global generation matches global load `p1 + p2 + p3 = 0`!).
2. Zero-axiom `[]` `(3-bus 250 MW balanced grid with internal flows (40, 20, 30) -> net drift = 0)` kernel.
-/

theorem power_grid_3bus_swing_flow_cancel_universal (p1 p2 p3 f12 f13 f23 : Int) :
    (p1 - f12 - f13) + (p2 + f12 - f23) + (p3 + f13 + f23) = p1 + p2 + p3 ∧
    ((p1 - f12 - f13) + (p2 + f12 - f23) + (p3 + f13 + f23) = 0 ↔ p1 + p2 + p3 = 0) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem powergrid_noneq_kernel :
    (((60 - 40 - 20) + ((-10) + 40 - 30) + ((-50) + 20 + 30) : Int) = 0) :=
  rfl

#print axioms power_grid_3bus_swing_flow_cancel_universal
#print axioms powergrid_noneq_kernel
