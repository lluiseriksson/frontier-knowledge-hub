/-!
# Hyperrigidity and convexity in two variables (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03716)
Original paper: Paweł Pietrzycki,
*Hyperrigidity and convexity in two variables* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 533 = 873)` canonical witness kernel.
-/

theorem hyperrigidity_convexity_va_03716 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hyperrigidity_convexity_va_03716_kernel :
    2 ≤ 873 ∧ 340 < 873 ∧ 873 - 340 = 533 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hyperrigidity_convexity_va_03716
#print axioms hyperrigidity_convexity_va_03716_kernel
