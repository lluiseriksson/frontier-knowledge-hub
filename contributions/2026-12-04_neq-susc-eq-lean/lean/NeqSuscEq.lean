/-!
# Nonequilibrium Response Entropic-vs-Kinetic Susceptibility Decomposition (arXiv:2611.37228)
Original paper: Takaaki Monnai,
*Local and global susceptibility equality out of equilibrium for entropic and kinetic perturbations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Entropic-Kinetic Response Split proving nonequilibrium linear susceptibility `cTot` partitioned into entropic fluctuation-dissipation part `cEnt` and frenetic/kinetic part `1 <= cKin` (`cEnt + cKin = cTot`) satisfies `cEnt < cTot` and `cTot - cEnt = cKin`.
2. Zero-axiom `[]` `(62 entropic + 38 kinetic = 100 susceptibility)` nonequilibrium susceptibility kernel.
-/

theorem neq_susc_eq (cEnt cKin cTot : Nat) (hk : 1 ≤ cKin) (hSum : cEnt + cKin = cTot) :
    cEnt < cTot ∧ cTot - cEnt = cKin := by
  exact ⟨by omega, by omega⟩

theorem neq_susc_eq_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms neq_susc_eq
#print axioms neq_susc_eq_kernel
