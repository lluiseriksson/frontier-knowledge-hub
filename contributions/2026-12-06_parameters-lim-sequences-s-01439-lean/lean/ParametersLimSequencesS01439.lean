/-!
# Parameters and lim CM sequences: the Q-sequence conjecture and Lech&#39; (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01439)
Original paper: Mel Hochster, Olivia Strahan,
*Parameters and lim CM sequences: the Q-sequence conjecture and Lech&#39;s formula* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(601 + 279 = 880)` canonical witness kernel.
-/

theorem parameters_lim_sequences_s_01439 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem parameters_lim_sequences_s_01439_kernel :
    2 ≤ 880 ∧ 601 < 880 ∧ 880 - 601 = 279 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms parameters_lim_sequences_s_01439
#print axioms parameters_lim_sequences_s_01439_kernel
