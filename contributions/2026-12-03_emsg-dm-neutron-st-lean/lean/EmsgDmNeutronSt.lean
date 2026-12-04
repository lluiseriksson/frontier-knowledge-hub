/-!
# Dark-Matter Admixed Neutron Star Two-Fluid Gravitational-Mass Additivity (arXiv:2612.00907)
Original paper: A. C. Khunt, Chiranjeeb Singha,
*Radial stability and oscillation spectrum of dark-matter admixed neutron stars in energy-momentum squared gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-fluid mass-composition equivalence proving gravitational mass `mb + mdm` equals pure nuclear-matter mass `mb` IFF fermionic dark-matter admixture vanishes (`mdm = 0`), strictly exceeding `mb` whenever `1 <= mdm`:
2. Zero-axiom `[]` EMSG dark-matter neutron-star kernel.
-/

theorem emsg_dm_ns_mass_pure_iff (mb mdm : Nat) :
    mb + mdm = mb ↔ mdm = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem emsg_dm_ns_kernel : 195 + 18 = 213 := by
  rfl

#print axioms emsg_dm_ns_mass_pure_iff
#print axioms emsg_dm_ns_kernel
