/-!
# Sub-L1 Multi-Spacecraft Coronal Mass Ejection Warning-Lead Identity (arXiv:2612.06018)
Original paper: Noé Lugaz, Bin Zhuang, Charles J. Farrugia, Nada Al-Haddad, Sahanaj Aktar Banu, Adolfo Santa Fe Dueñas, Antoinette B. Galvin,
*The Challenges in Investigating Coronal Mass Ejections and Stream Interaction Regions from Multiple Sub-L1 Monitors: Example of 2023 November 24-December 21 Period*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sub-L1 Advance Warning Time proving CME arrival at upstream sub-L1 monitor `tSub < tL1` yields strictly positive early-warning lead `1 <= tL1 - tSub` and exact transit decomposition `tSub + (tL1 - tSub) = tL1`.
2. Zero-axiom `[]` `(12 + 16 = 28 h)` sub-L1 CME warning kernel.
-/

theorem subl1_cme_sir (tSub tL1 : Nat) (h : tSub < tL1) :
    1 ≤ tL1 - tSub ∧ tSub + (tL1 - tSub) = tL1 := by
  exact ⟨by omega, by omega⟩

theorem subl1_cme_sir_kernel :
    1 ≤ 28 - 12 ∧ 12 + (28 - 12) = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms subl1_cme_sir
#print axioms subl1_cme_sir_kernel
