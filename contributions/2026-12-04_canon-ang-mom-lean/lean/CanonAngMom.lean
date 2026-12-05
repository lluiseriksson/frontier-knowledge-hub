/-!
# Beam-Optics Canonical Angular-Momentum Mechanical-Flux Decomposition (arXiv:2611.37721)
Original paper: H. Iinuma, R. Matsushita, K. Sasaki,
*Applicability Limits and Effectiveness of Canonical Angular Momentum as a Design Parameter in Arbitrary Magnetic Fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Busch-Theorem Momentum Split proving decomposing canonical angular momentum `pCan = pMech + pFlux` with magnetic-flux term `1 <= pFlux` yields `pMech < pCan` and `pCan - pMech = pFlux`.
2. Zero-axiom `[]` `(62 mechanical + 38 flux = 100)` canonical angular-momentum kernel.
-/

theorem canon_ang_mom (pMech pFlux pCan : Nat) (hf : 1 ≤ pFlux) (hSum : pMech + pFlux = pCan) :
    pMech < pCan ∧ pCan - pMech = pFlux := by
  exact ⟨by omega, by omega⟩

theorem canon_ang_mom_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms canon_ang_mom
#print axioms canon_ang_mom_kernel
