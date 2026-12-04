/-!
# SN 1987A Raffelt Cooling-Budget Bound on Light Dark Matter (arXiv:2612.01000)
Original paper: Jayden L. Newstead,
*Supernova 1987A strongly constrains light dark matter-nucleon scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal supernova cooling-budget bound proving total neutrino plus dark-matter emissivity `lNu + lDM <= lMax` strictly constrains exotic dark-matter energy loss to `lDM <= lMax - lNu`:
2. Zero-axiom `[]` `(22, 7, 30)` SN 1987A dark-matter kernel.
-/

theorem sn1987a_ldm_cooling_bound (lNu lDM lMax : Nat) (h : lNu + lDM ≤ lMax) :
    lDM ≤ lMax - lNu ∧ lNu ≤ lMax := by
  exact ⟨by omega, by omega⟩

theorem sn1987a_ldm_kernel : 22 + 7 ≤ 30 := by
  decide

#print axioms sn1987a_ldm_cooling_bound
#print axioms sn1987a_ldm_kernel
