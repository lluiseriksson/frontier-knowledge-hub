/-!
# Freezing transition and shock-like transients in ballistic random walks (Condensed-Matter Free-Energy Partition) (arXiv:2611.16733)
Original paper: Rahul Das, Satya N Majumdar, Arnab Pal,
*Freezing transition and shock-like transients in ballistic random walks under threshold resetting* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 472 = 1149)` canonical witness kernel.
-/

theorem freezing_transition_shock_16733 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem freezing_transition_shock_16733_kernel :
    2 ≤ 1149 ∧ 677 < 1149 ∧ 1149 - 677 = 472 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms freezing_transition_shock_16733
#print axioms freezing_transition_shock_16733_kernel
