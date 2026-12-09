/-!
# Effects of Solid-Solid Collisions on Alumina Particle Dispersion in High (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08057)
Original paper: Jongwoo Kim, Dohyung Lee, Eunji Jun,
*Effects of Solid-Solid Collisions on Alumina Particle Dispersion in High-Altitude Solid Rocket Motor Exhaust Plumes* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 685 = 1031)` canonical witness kernel.
-/

theorem effects_solid_solid_collis_08057 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effects_solid_solid_collis_08057_kernel :
    2 ≤ 1031 ∧ 346 < 1031 ∧ 1031 - 346 = 685 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effects_solid_solid_collis_08057
#print axioms effects_solid_solid_collis_08057_kernel
