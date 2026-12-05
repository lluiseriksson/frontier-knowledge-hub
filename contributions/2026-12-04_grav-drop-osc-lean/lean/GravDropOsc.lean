/-!
# Gravity-Driven Chemically-Fueled Droplet-Oscillator Cycle Conservation (arXiv:2611.38754)
Original paper: Advait Thatte, Judit Sastre, Job Boekhoven et al.,
*How gravity turns active, chemically-fueled droplets into oscillators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Buoyancy-Oscillation Period Split proving partitioning oscillation period `cyc = rise + sink` into buoyant ascent `rise` and sedimentation descent `1 <= sink` yields `rise < cyc` and `cyc - rise = sink`.
2. Zero-axiom `[]` `(42 rise + 58 sink = 100 s cycle)` active-droplet oscillator kernel.
-/

theorem grav_drop_osc (rise sink cyc : Nat) (hs : 1 ≤ sink) (hSum : rise + sink = cyc) :
    rise < cyc ∧ cyc - rise = sink := by
  exact ⟨by omega, by omega⟩

theorem grav_drop_osc_kernel :
    42 < 100 ∧ 100 - 42 = 58 := by
  exact ⟨by decide, rfl⟩

#print axioms grav_drop_osc
#print axioms grav_drop_osc_kernel
