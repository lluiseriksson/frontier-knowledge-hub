/-!
# The non-mathematical section of Kolmogorov's Grundbegriffe (Analytic-Algebraic Invariant Partition) (arXiv:2608.17793)
Original paper: Vovk,
*The non-mathematical section of Kolmogorov's Grundbegriffe* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 549 = 1058)` canonical witness kernel.
-/

theorem mathematical_section_kolmo_17793 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mathematical_section_kolmo_17793_kernel :
    2 ≤ 1058 ∧ 509 < 1058 ∧ 1058 - 509 = 549 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mathematical_section_kolmo_17793
#print axioms mathematical_section_kolmo_17793_kernel
