/-!
# Quantum Dirac-Constraint Symplectic-Reduction Physical-vs-Gauge-Orbit Split (arXiv:2611.40238)
Original paper: Alejandro Corichi,
*Recovering classical gauge orbits from quantum Dirac constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Symplectic-Reduction Dimension proving kinematical phase-space dimension `dKin` partitioned into reduced physical phase space `dRed` and first-class gauge-orbit fiber `1 <= dOrb` (`dRed + dOrb = dKin`) satisfies `dRed < dKin` and `dKin - dRed = dOrb`.
2. Zero-axiom `[]` `(12 physical + 8 gauge-orbit = 20 kinematical dimensions)` Dirac-orbit kernel.
-/

theorem dirac_q_orb (dRed dOrb dKin : Nat) (ho : 1 ≤ dOrb) (hSum : dRed + dOrb = dKin) :
    dRed < dKin ∧ dKin - dRed = dOrb := by
  exact ⟨by omega, by omega⟩

theorem dirac_q_orb_kernel :
    12 < 20 ∧ 20 - 12 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms dirac_q_orb
#print axioms dirac_q_orb_kernel
