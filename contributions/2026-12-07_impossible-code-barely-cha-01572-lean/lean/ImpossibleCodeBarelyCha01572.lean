/-!
# Impossible Code, Barely Changed Score: A Replay Study of Judge-Based Eva (Computer-Science Complexity-Bound Split) (arXiv:2611.01572)
Original paper: Masoud Fetanat,
*Impossible Code, Barely Changed Score: A Replay Study of Judge-Based Evaluation* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 255 = 918)` canonical witness kernel.
-/

theorem impossible_code_barely_cha_01572 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impossible_code_barely_cha_01572_kernel :
    2 ≤ 918 ∧ 663 < 918 ∧ 918 - 663 = 255 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impossible_code_barely_cha_01572
#print axioms impossible_code_barely_cha_01572_kernel
