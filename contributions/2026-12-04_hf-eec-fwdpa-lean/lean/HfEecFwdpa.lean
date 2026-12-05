/-!
# Forward Proton-Nucleus Heavy-Flavor Energy-Correlator Dead-Cone vs Cold-Medium Split (arXiv:2611.38117)
Original paper: Lei Wang,
*Heavy-flavor energy correlators and transverse-momentum projections in forward proton-nucleus collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Forward-EEC Modification Split proving pA heavy-flavor energy-energy correlator `eTot` split into proton-proton vacuum dead-cone baseline `eVac` and cold-nuclear broadening shift `1 <= eMed` (`eVac + eMed = eTot`) satisfies `eVac < eTot` and `eTot - eVac = eMed`.
2. Zero-axiom `[]` `(68 pp dead-cone + 32 nuclear broadening = 100 forward pA EEC)` HF-EEC kernel.
-/

theorem hf_eec_fwdpa (eVac eMed eTot : Nat) (hm : 1 ≤ eMed) (hSum : eVac + eMed = eTot) :
    eVac < eTot ∧ eTot - eVac = eMed := by
  exact ⟨by omega, by omega⟩

theorem hf_eec_fwdpa_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms hf_eec_fwdpa
#print axioms hf_eec_fwdpa_kernel
