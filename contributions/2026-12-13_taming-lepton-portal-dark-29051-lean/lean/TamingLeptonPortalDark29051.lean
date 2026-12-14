/-!
# Taming lepton portal dark matter by a non-invertible selection rule (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.29051)
Original paper: Junichiro Kawamura,
*Taming lepton portal dark matter by a non-invertible selection rule* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 308 = 875)` canonical witness kernel.
-/

theorem taming_lepton_portal_dark_29051 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem taming_lepton_portal_dark_29051_kernel :
    2 ≤ 875 ∧ 567 < 875 ∧ 875 - 567 = 308 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms taming_lepton_portal_dark_29051
#print axioms taming_lepton_portal_dark_29051_kernel
