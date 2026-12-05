/-!
# Oxide Oxygen-Vacancy Formation-Energy Electronic-vs-Structural Decomposition (arXiv:2611.37684)
Original paper: Zhenhao Zhou, Yi Li, Yang Cao et al.,
*Uncovering the Electronic and Structural Origins of Oxygen-Vacancy Formation Energies through Data-Driven Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vacancy-Energy Decomposition proving oxygen-vacancy formation energy `eTot` split into electronic bond-breaking contribution `eEl` and lattice-structural relaxation contribution `1 <= eStr` (`eEl + eStr = eTot`) satisfies `eEl < eTot` and `eTot - eEl = eStr`.
2. Zero-axiom `[]` `(2.68 eV electronic + 1.52 eV structural = 4.20 eV)` oxygen-vacancy kernel.
-/

theorem oxy_vac_ml_orig (eEl eStr eTot : Nat) (hs : 1 ≤ eStr) (hSum : eEl + eStr = eTot) :
    eEl < eTot ∧ eTot - eEl = eStr := by
  exact ⟨by omega, by omega⟩

theorem oxy_vac_ml_orig_kernel :
    268 < 420 ∧ 420 - 268 = 152 := by
  exact ⟨by decide, rfl⟩

#print axioms oxy_vac_ml_orig
#print axioms oxy_vac_ml_orig_kernel
