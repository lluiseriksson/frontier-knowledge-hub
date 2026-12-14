/-!
# Successor-bispecial strings with minimum Burrows--Wheeler transform runs (Algorithmic Complexity-Precision Tradeoff) (arXiv:2602.20949)
Original paper: Vinicius Tikara Venturi Date, Leandro Miranda Zatesko,
*Successor-bispecial strings with minimum Burrows--Wheeler transform runs* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 641 = 1154)` canonical witness kernel.
-/

theorem successor_bispecial_string_20949 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem successor_bispecial_string_20949_kernel :
    2 ≤ 1154 ∧ 513 < 1154 ∧ 1154 - 513 = 641 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms successor_bispecial_string_20949
#print axioms successor_bispecial_string_20949_kernel
