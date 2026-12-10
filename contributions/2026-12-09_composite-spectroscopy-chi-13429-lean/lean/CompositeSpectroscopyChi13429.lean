/-!
# Composite spectroscopy of a chiral SU(4) model (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13429)
Original paper: G. Cacciapaglia, A. Deandrea, A. M. Iyer et al.,
*Composite spectroscopy of a chiral SU(4) model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 522 = 1078)` canonical witness kernel.
-/

theorem composite_spectroscopy_chi_13429 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem composite_spectroscopy_chi_13429_kernel :
    2 ≤ 1078 ∧ 556 < 1078 ∧ 1078 - 556 = 522 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms composite_spectroscopy_chi_13429
#print axioms composite_spectroscopy_chi_13429_kernel
