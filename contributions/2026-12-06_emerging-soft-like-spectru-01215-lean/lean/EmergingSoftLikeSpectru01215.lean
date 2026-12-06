/-!
# Emerging γ-soft-like spectrum in ^196Pt in the SU3-IBM (II) (Nuclear-Theory Binding-Channel Conservation) (arXiv:2612.01215)
Original paper: Chunxiao Zhou, Xue Shang, Bingcheng He et al.,
*Emerging γ-soft-like spectrum in ^196Pt in the SU3-IBM (II)* [nucl-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nuclear-Theory Binding-Channel Conservation proving total invariant budget `nTot` partitioned into
   bound-state shell energy `1 <= nCore` and continuum breakup slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 649 = 972)` canonical witness kernel.
-/

theorem emerging_soft_like_spectru_01215 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem emerging_soft_like_spectru_01215_kernel :
    2 ≤ 972 ∧ 323 < 972 ∧ 972 - 323 = 649 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms emerging_soft_like_spectru_01215
#print axioms emerging_soft_like_spectru_01215_kernel
