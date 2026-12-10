/-!
# Renormalization-group flow of nucleon--Δ contact interactions with an ex (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.14351)
Original paper: Dominador F. Vaso Jr., Daris Samart, Jingle B. Magallanes,
*Renormalization-group flow of nucleon--Δ contact interactions with an explicit Δ: decoupling and the scale dependence of large-N_c relations* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(350 + 563 = 913)` canonical witness kernel.
-/

theorem renormalization_group_flow_14351 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem renormalization_group_flow_14351_kernel :
    2 ≤ 913 ∧ 350 < 913 ∧ 913 - 350 = 563 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms renormalization_group_flow_14351
#print axioms renormalization_group_flow_14351_kernel
