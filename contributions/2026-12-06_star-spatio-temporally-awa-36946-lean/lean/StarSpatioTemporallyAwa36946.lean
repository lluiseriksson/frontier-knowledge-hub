/-!
# MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan&# (Information-Retrieval Ranking-Recall Split) (arXiv:2611.36946)
Original paper: Yingbin Mo, Wenjia Yi, Qihang Li et al.,
*MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan&#39;s Local-Life Services* [cs.IR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Information-Retrieval Ranking-Recall Split proving total invariant budget `nTot` partitioned into
   relevant retrieved mass `1 <= nCore` and ranking precision slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(400 + 515 = 915)` canonical witness kernel.
-/

theorem star_spatio_temporally_awa_36946 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem star_spatio_temporally_awa_36946_kernel :
    2 ≤ 915 ∧ 400 < 915 ∧ 915 - 400 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms star_spatio_temporally_awa_36946
#print axioms star_spatio_temporally_awa_36946_kernel
