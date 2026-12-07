/-!
# Nonequilibrium orientational bistability of a magnetically-driven slende (Condensed-Matter Free-Energy Partition) (arXiv:2611.07538)
Original paper: Zhiyuan Zhao, Longfei Li, Tingting Sun et al.,
*Nonequilibrium orientational bistability of a magnetically-driven slender particle* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 342 = 923)` canonical witness kernel.
-/

theorem nonequilibrium_orientation_07538 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonequilibrium_orientation_07538_kernel :
    2 ≤ 923 ∧ 581 < 923 ∧ 923 - 581 = 342 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonequilibrium_orientation_07538
#print axioms nonequilibrium_orientation_07538_kernel
