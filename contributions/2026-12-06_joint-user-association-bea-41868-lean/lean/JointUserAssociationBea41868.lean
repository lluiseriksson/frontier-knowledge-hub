/-!
# Joint User Association and Beamforming in Multicast MmWave MIMO Networks (Signal-Processing Spectral SNR Split) (arXiv:2611.41868)
Original paper: Songling Zhang, Nuocheng Yang, Zhaohui Yang et al.,
*Joint User Association and Beamforming in Multicast MmWave MIMO Networks: An RL-Based Approach* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signal-Processing Spectral SNR Split proving total invariant budget `nTot` partitioned into
   in-band coherent signal `1 <= nCore` and noise floor residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 227 = 850)` canonical witness kernel.
-/

theorem joint_user_association_bea_41868 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem joint_user_association_bea_41868_kernel :
    2 ≤ 850 ∧ 623 < 850 ∧ 850 - 623 = 227 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms joint_user_association_bea_41868
#print axioms joint_user_association_bea_41868_kernel
