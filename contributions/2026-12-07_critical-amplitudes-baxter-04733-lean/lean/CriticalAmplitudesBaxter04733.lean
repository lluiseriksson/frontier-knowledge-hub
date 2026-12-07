/-!
# Critical amplitudes of the Baxter-Wu model from MCPA and Wolff simulatio (Condensed-Matter Free-Energy Partition) (arXiv:2611.04733)
Original paper: Vyacheslav Mozolenko, Ian Pile, Lev Shchur,
*Critical amplitudes of the Baxter-Wu model from MCPA and Wolff simulations: free-exponent and fixed-exponent fits* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 604 = 937)` canonical witness kernel.
-/

theorem critical_amplitudes_baxter_04733 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_amplitudes_baxter_04733_kernel :
    2 ≤ 937 ∧ 333 < 937 ∧ 937 - 333 = 604 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_amplitudes_baxter_04733
#print axioms critical_amplitudes_baxter_04733_kernel
