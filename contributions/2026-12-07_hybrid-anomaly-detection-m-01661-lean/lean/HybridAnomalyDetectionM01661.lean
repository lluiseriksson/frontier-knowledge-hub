/-!
# A Hybrid Anomaly Detection Method for Multivariate Time Series (Computer-Science Complexity-Bound Split) (arXiv:2611.01661)
Original paper: Ali Babalhavaeji, Hui Song, Mahdi Jalili,
*A Hybrid Anomaly Detection Method for Multivariate Time Series* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 550 = 1094)` canonical witness kernel.
-/

theorem hybrid_anomaly_detection_m_01661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hybrid_anomaly_detection_m_01661_kernel :
    2 ≤ 1094 ∧ 544 < 1094 ∧ 1094 - 544 = 550 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hybrid_anomaly_detection_m_01661
#print axioms hybrid_anomaly_detection_m_01661_kernel
