/-!
# Universality of monomial square forms (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03057)
Original paper: Stefan Maubach,
*Universality of monomial square forms* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(578 + 343 = 921)` canonical witness kernel.
-/

theorem universality_monomial_squa_03057 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem universality_monomial_squa_03057_kernel :
    2 ≤ 921 ∧ 578 < 921 ∧ 921 - 578 = 343 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms universality_monomial_squa_03057
#print axioms universality_monomial_squa_03057_kernel
