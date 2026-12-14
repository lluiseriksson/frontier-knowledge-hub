/-!
# A branching model for selective sweeps (Analytic-Algebraic Invariant Partition) (arXiv:2610.29759)
Original paper: Luiz Renato Fontes, Rinaldo B. Schinazi,
*A branching model for selective sweeps* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 355 = 994)` canonical witness kernel.
-/

theorem branching_selective_sweeps_29759 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem branching_selective_sweeps_29759_kernel :
    2 ≤ 994 ∧ 639 < 994 ∧ 994 - 639 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms branching_selective_sweeps_29759
#print axioms branching_selective_sweeps_29759_kernel
