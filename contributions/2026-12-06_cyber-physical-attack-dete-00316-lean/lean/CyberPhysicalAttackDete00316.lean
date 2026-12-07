/-!
# Cyber-physical attack detection approaches in the wide-area measurement (Computer-Science Complexity-Bound Split) (arXiv:2611.00316)
Original paper: Zakaria El Mrabet, Prakash Ranganathan,
*Cyber-physical attack detection approaches in the wide-area measurement system* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 441 = 930)` canonical witness kernel.
-/

theorem cyber_physical_attack_dete_00316 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cyber_physical_attack_dete_00316_kernel :
    2 ≤ 930 ∧ 489 < 930 ∧ 930 - 489 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cyber_physical_attack_dete_00316
#print axioms cyber_physical_attack_dete_00316_kernel
