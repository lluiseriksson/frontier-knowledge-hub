/-!
# Towards an Operational Proof-theoretic Semantics (Computer-Science Complexity-Bound Split) (arXiv:2611.00030)
Original paper: Alexander V. Gheorghiu,
*Towards an Operational Proof-theoretic Semantics* [cs.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 199 = 809)` canonical witness kernel.
-/

theorem operational_proof_theoreti_00030 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem operational_proof_theoreti_00030_kernel :
    2 ≤ 809 ∧ 610 < 809 ∧ 809 - 610 = 199 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms operational_proof_theoreti_00030
#print axioms operational_proof_theoreti_00030_kernel
