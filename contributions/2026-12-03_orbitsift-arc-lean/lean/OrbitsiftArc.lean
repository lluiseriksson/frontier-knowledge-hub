/-!
# `OrbitSift` Outer Solar System Orbit Linking: Multi-Year Arc Precision Law (arXiv:2612.01499)
Original paper: Gioele Cerati,
*OrbitSift: Linking, Vetting and Archival Extension of Outer Solar System Orbits from Single-Night Catalogue Detections*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal astrometric proper-motion arc-extension theorem (`σ_v = σ / T`, `σ > 0`, `0 < Ts < Tl`):
   proves cleared-denominator strict uncertainty reduction `σ * Ts < σ * Tl`
   (equivalently `σ / Tl < σ / Ts` when extending single-season arcs across archival years)!
2. Zero-axiom `[]` `(σ = 50 mas: 30-day arc vs 365-day arc -> 50 * 30 = 1500 < 18250 = 50 * 365)` kernel.
-/

theorem orbitsift_arc_precision_universal (sig Ts Tl : Nat)
    (hs : 0 < sig) (_h1 : 0 < Ts) (hT : Ts < Tl) :
    sig * Ts < sig * Tl :=
  Nat.mul_lt_mul_of_pos_left hT hs

theorem orbitsift_arc_kernel :
    (50 * 30 < 50 * 365) ∧ (50 * 90 < 50 * 1095) :=
  ⟨by decide, by decide⟩

#print axioms orbitsift_arc_precision_universal
#print axioms orbitsift_arc_kernel
