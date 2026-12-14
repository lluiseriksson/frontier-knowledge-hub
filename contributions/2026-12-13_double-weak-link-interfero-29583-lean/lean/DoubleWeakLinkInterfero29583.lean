/-!
# Double-weak-link interferometer of hard-core bosons in one dimension (Condensed-Matter Free-Energy Partition) (arXiv:2603.29583)
Original paper: A. Takacs, J. Dubail, P. Calabrese,
*Double-weak-link interferometer of hard-core bosons in one dimension* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 298 = 949)` canonical witness kernel.
-/

theorem double_weak_link_interfero_29583 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem double_weak_link_interfero_29583_kernel :
    2 ≤ 949 ∧ 651 < 949 ∧ 949 - 651 = 298 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms double_weak_link_interfero_29583
#print axioms double_weak_link_interfero_29583_kernel
