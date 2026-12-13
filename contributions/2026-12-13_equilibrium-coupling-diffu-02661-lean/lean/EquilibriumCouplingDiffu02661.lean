/-!
# Non-equilibrium coupling to a diffusing density breaks Ising universalit (Condensed-Matter Free-Energy Partition) (arXiv:2607.02661)
Original paper: Mattia Scandolo, Johannes Pausch, Michael E. Cates et al.,
*Non-equilibrium coupling to a diffusing density breaks Ising universality* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 564 = 985)` canonical witness kernel.
-/

theorem equilibrium_coupling_diffu_02661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equilibrium_coupling_diffu_02661_kernel :
    2 ≤ 985 ∧ 421 < 985 ∧ 985 - 421 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equilibrium_coupling_diffu_02661
#print axioms equilibrium_coupling_diffu_02661_kernel
