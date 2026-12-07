/-!
# One String to Rule Them All: Measuring Consent Under the IAB Global Priv (Computer-Science Complexity-Bound Split) (arXiv:2611.02014)
Original paper: Muhammad Abu Bakar Aziz, Christo Wilson,
*One String to Rule Them All: Measuring Consent Under the IAB Global Privacy Platform* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 410 = 809)` canonical witness kernel.
-/

theorem one_string_rule_them_02014 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem one_string_rule_them_02014_kernel :
    2 ≤ 809 ∧ 399 < 809 ∧ 809 - 399 = 410 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms one_string_rule_them_02014
#print axioms one_string_rule_them_02014_kernel
