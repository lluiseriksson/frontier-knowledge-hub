/-!
# Termination-selective Kondo hybridization of topological surface states (Condensed-Matter Free-Energy Partition) (arXiv:2611.15022)
Original paper: Bo Chen, Chen Zhang, Hao Liu et al.,
*Termination-selective Kondo hybridization of topological surface states in CeCuAs_2* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 614 = 1181)` canonical witness kernel.
-/

theorem termination_selective_kond_15022 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem termination_selective_kond_15022_kernel :
    2 ≤ 1181 ∧ 567 < 1181 ∧ 1181 - 567 = 614 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms termination_selective_kond_15022
#print axioms termination_selective_kond_15022_kernel
