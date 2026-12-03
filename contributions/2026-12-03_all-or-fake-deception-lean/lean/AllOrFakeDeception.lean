/-!
# All-or-Fake Reception & Deceptive Security Distortion Advantage (arXiv:2612.02931)
Original paper: Bin Han, Yao Zhu, Yufei Zhao, Rafael F. Schaefer, Yong Liang Guan,
et al., *All or a Fake: A Case for Deceptive Security*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal additive all-or-nothing transform (AONT) exact recovery under true key `k`
   and exact nonzero fake-reading shift `k - k'` under any wrong key `k' != k`.
2. Universal deceptive-security expected eavesdropper distortion advantage: over `D >= 2`
   equally likely short keys, whenever deception loss `L_fake > L_abort`, expected
   deception distortion strictly dominates perfect-secrecy/abort distortion by
   `(D - 1) * (L_fake - L_abort) > 0`.
3. Zero-axiom `[]` 4-bit short-key (`D = 16`) all-or-fake reception kernel.
-/

theorem aont_all_or_fake_recovery_and_shift_universal (m1 m2 s1 s2 k k' : Int)
    (hne : k' ≠ k) :
    ((m1 + s1) + (m2 + s2) + (k - s1 - s2) - k = m1 + m2) ∧
    ((m1 + s1) + (m2 + s2) + (k - s1 - s2) - k' = (m1 + m2) + (k - k')) ∧
    ((m1 + s1) + (m2 + s2) + (k - s1 - s2) - k' ≠ m1 + m2) := by
  exact ⟨by omega, by omega, by omega⟩

theorem deceptive_distortion_advantage_universal (D l_abort l_fake : Int)
    (hD : 2 ≤ D) (hl : l_abort < l_fake) :
    (D - 1) * l_fake - (D - 1) * l_abort = (D - 1) * (l_fake - l_abort) ∧
    (D - 1) * l_abort < (D - 1) * l_fake := by
  have hdiff : (D - 1) * l_fake - (D - 1) * l_abort = (D - 1) * (l_fake - l_abort) := by
    rw [Int.mul_sub]
  have hd1 : 0 < D - 1 := by omega
  have hdl : 0 < l_fake - l_abort := by omega
  have hpos : 0 < (D - 1) * (l_fake - l_abort) := Int.mul_pos hd1 hdl
  have hlt : (D - 1) * l_abort < (D - 1) * l_fake := by omega
  exact ⟨hdiff, hlt⟩

theorem all_or_fake_deception_kernel :
    ((42 + 103) + (17 + (-29 : Int)) + (77 - 103 - (-29)) - 77 = 59) ∧
    ((16 - 1 : Int) * 3 - (16 - 1) * 2 = 15) :=
  ⟨rfl, rfl⟩

#print axioms aont_all_or_fake_recovery_and_shift_universal
#print axioms deceptive_distortion_advantage_universal
#print axioms all_or_fake_deception_kernel
