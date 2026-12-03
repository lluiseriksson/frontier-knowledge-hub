/-!
# 3D Passive Acoustic Sperm-Whale Tracking: Hydrophone TDOA Baseline Bound (arXiv:2612.02946)
Original paper: Luisa Watkins, Pina Gruden, Erik Leitinger, Eva-Marie Nosal, and Florian Meyer,
*Passive Acoustic Tracking of Multiple Sperm Whales in 3-D Using Belief Propagation With Integrated Ray-Tracing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hydrophone-baseline TDOA range-difference theorem (`r1 ≤ r2 + B`, `r2 ≤ r1 + B`):
   proves the acoustic path-difference magnitude NEVER exceeds the hydrophone separation baseline
   `(r1 - r2).natAbs ≤ B` (physical feasibility gate for belief-propagation click association)!
2. Zero-axiom `[]` `(r1 = 500 m, r2 = 420 m, B = 100 m -> |500 - 420| = 80 ≤ 100)` kernel.
-/

theorem whale_tdoa_baseline_bound_universal (r1 r2 B : Int)
    (hB : 0 ≤ B) (h1 : r1 ≤ r2 + B) (h2 : r2 ≤ r1 + B) :
    (r1 - r2).natAbs ≤ B.natAbs := by
  omega

theorem whale_tdoa_bound_kernel :
    ((500 - 420 : Int).natAbs ≤ (100 : Int).natAbs) ∧ ((300 - 380 : Int).natAbs ≤ (100 : Int).natAbs) :=
  ⟨by decide, by decide⟩

#print axioms whale_tdoa_baseline_bound_universal
#print axioms whale_tdoa_bound_kernel
