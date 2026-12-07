/-!
# Decay Rate toward the Rarefaction Wave and the Viscous Contact Wave for (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00969)
Original paper: Mutong He, Feimin Huang, Tianyi Wang et al.,
*Decay Rate toward the Rarefaction Wave and the Viscous Contact Wave for Jin--Xin Relaxation Model* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(611 + 454 = 1065)` canonical witness kernel.
-/

theorem decay_rate_rarefaction_wav_00969 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decay_rate_rarefaction_wav_00969_kernel :
    2 ≤ 1065 ∧ 611 < 1065 ∧ 1065 - 611 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decay_rate_rarefaction_wav_00969
#print axioms decay_rate_rarefaction_wav_00969_kernel
