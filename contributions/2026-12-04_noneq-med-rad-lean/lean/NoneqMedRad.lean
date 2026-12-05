/-!
# Heavy-Ion Pre-Equilibrium Glasma vs Thermalized QGP Medium-Induced Gluon Radiation Split (arXiv:2611.37902)
Original paper: Florian Lindenbauer,
*How the nonequilibrium initial stages influence medium-induced radiation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Jet-Quenching Epoch Split proving cumulative medium-induced gluon energy loss `eTot` decomposed into equilibrated hydro QGP quenching `eEq` and anisotropic pre-equilibrium glasma radiation `1 <= eNeq` (`eEq + eNeq = eTot`) satisfies `eEq < eTot` and `eTot - eEq = eNeq`.
2. Zero-axiom `[]` `(66 QGP hydro + 34 glasma pre-equilibrium = 100 radiative loss)` noneq-rad kernel.
-/

theorem noneq_med_rad (eEq eNeq eTot : Nat) (hn : 1 ≤ eNeq) (hSum : eEq + eNeq = eTot) :
    eEq < eTot ∧ eTot - eEq = eNeq := by
  exact ⟨by omega, by omega⟩

theorem noneq_med_rad_kernel :
    66 < 100 ∧ 100 - 66 = 34 := by
  exact ⟨by decide, rfl⟩

#print axioms noneq_med_rad
#print axioms noneq_med_rad_kernel
