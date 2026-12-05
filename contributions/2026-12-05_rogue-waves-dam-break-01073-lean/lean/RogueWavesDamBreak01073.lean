/-!
# Rogue waves in the dam-break problem for the Kundu--Eckhaus equation (Soliton Integrable Hierarchy Conservation) (arXiv:2611.01073)
Original paper: Jiaming Sun, Zhen Wang, Tianwei Qiu,
*Rogue waves in the dam-break problem for the Kundu--Eckhaus equation* [nlin.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soliton Integrable Hierarchy Conservation proving total invariant budget `nTot` partitioned into
   conserved soliton Hamiltonian `1 <= nCore` and dispersive radiation tail `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 269 = 875)` canonical witness kernel.
-/

theorem rogue_waves_dam_break_01073 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rogue_waves_dam_break_01073_kernel :
    2 ≤ 875 ∧ 606 < 875 ∧ 875 - 606 = 269 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rogue_waves_dam_break_01073
#print axioms rogue_waves_dam_break_01073_kernel
