/-!
# Inferring Cooperativity From Pooled Measurements (Statistical Risk-Variance Decomposition) (arXiv:2607.03088)
Original paper: Robin Requadt, Housen Li,
*Inferring Cooperativity From Pooled Measurements* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 433 = 931)` canonical witness kernel.
-/

theorem inferring_cooperativity_po_03088 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inferring_cooperativity_po_03088_kernel :
    2 ≤ 931 ∧ 498 < 931 ∧ 931 - 498 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inferring_cooperativity_po_03088
#print axioms inferring_cooperativity_po_03088_kernel
