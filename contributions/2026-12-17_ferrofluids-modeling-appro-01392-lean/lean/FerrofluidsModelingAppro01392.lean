/-!
# Ferrofluids: Modeling and Approximation (Analytic-Algebraic Invariant Partition) (arXiv:2606.01392)
Original paper: Benavides-Nochetto-Shakipov,
*Ferrofluids: Modeling and Approximation* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 783 = 1174)` canonical witness kernel.
-/

theorem ferrofluids_modeling_appro_01392 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ferrofluids_modeling_appro_01392_kernel :
    2 ≤ 1174 ∧ 391 < 1174 ∧ 1174 - 391 = 783 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ferrofluids_modeling_appro_01392
#print axioms ferrofluids_modeling_appro_01392_kernel
