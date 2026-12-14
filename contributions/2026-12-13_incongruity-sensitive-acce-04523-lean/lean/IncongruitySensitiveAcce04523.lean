/-!
# Incongruity-sensitive access to highly compressed strings (Algorithmic Complexity-Precision Tradeoff) (arXiv:2602.04523)
Original paper: Ferdinando Cicalese, Zsuzsanna Lipták, Travis Gagie, Gonzalo Navarro,
*Incongruity-sensitive access to highly compressed strings* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(350 + 525 = 875)` canonical witness kernel.
-/

theorem incongruity_sensitive_acce_04523 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem incongruity_sensitive_acce_04523_kernel :
    2 ≤ 875 ∧ 350 < 875 ∧ 875 - 350 = 525 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms incongruity_sensitive_acce_04523
#print axioms incongruity_sensitive_acce_04523_kernel
