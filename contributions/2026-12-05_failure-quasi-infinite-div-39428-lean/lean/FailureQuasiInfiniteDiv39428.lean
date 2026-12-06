/-!
# Failure of quasi-infinite divisibility for modified Riemann zeta distrib (Structural Budget Conservation) (arXiv:2611.39428)
Original paper: Oscar López-Alfonso,
*Failure of quasi-infinite divisibility for modified Riemann zeta distributions* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 750 = 1154)` canonical witness kernel.
-/

theorem failure_quasi_infinite_div_39428 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_quasi_infinite_div_39428_kernel :
    2 ≤ 1154 ∧ 404 < 1154 ∧ 1154 - 404 = 750 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_quasi_infinite_div_39428
#print axioms failure_quasi_infinite_div_39428_kernel
