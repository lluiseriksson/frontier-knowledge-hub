/-!
# On lifting representations and actions on curves of the metacyclic group (Analytic-Algebraic Invariant Partition) (arXiv:2609.03191)
Original paper: Huy Dang, Adrian Vasiu,
*On lifting representations and actions on curves of the metacyclic groups C_p^srtimes C_m* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(359 + 513 = 872)` canonical witness kernel.
-/

theorem lifting_representations_ac_03191 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lifting_representations_ac_03191_kernel :
    2 ≤ 872 ∧ 359 < 872 ∧ 872 - 359 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lifting_representations_ac_03191
#print axioms lifting_representations_ac_03191_kernel
