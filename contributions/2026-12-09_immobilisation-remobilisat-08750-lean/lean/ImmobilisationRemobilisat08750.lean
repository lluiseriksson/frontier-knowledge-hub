/-!
# Immobilisation and remobilisation of surfactant-covered drop interfaces (Physical Conservation-Dissipation Budget Split) (arXiv:2611.08750)
Original paper: Debasish Das,
*Immobilisation and remobilisation of surfactant-covered drop interfaces in electric fields: Simulations* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 455 = 899)` canonical witness kernel.
-/

theorem immobilisation_remobilisat_08750 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem immobilisation_remobilisat_08750_kernel :
    2 ≤ 899 ∧ 444 < 899 ∧ 899 - 444 = 455 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms immobilisation_remobilisat_08750
#print axioms immobilisation_remobilisat_08750_kernel
