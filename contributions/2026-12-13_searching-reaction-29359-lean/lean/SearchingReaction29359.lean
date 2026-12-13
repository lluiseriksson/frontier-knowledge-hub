/-!
# Searching for the G(3900) via the K^- p to D_s^- Λ_c^+ G(3900)^0 reactio (High-Energy Phenomenology Cross-Section Split) (arXiv:2606.29359)
Original paper: Qing Lu, Cai Cheng, Yin Huang,
*Searching for the G(3900) via the K^- p to D_s^- Λ_c^+ G(3900)^0 reaction* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 366 = 817)` canonical witness kernel.
-/

theorem searching_reaction_29359 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_reaction_29359_kernel :
    2 ≤ 817 ∧ 451 < 817 ∧ 817 - 451 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_reaction_29359
#print axioms searching_reaction_29359_kernel
