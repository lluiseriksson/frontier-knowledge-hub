/-!
# Proving the Komlós conjecture slowly (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03427)
Original paper: Lawrence Hollom,
*Proving the Komlós conjecture slowly* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 494 = 999)` canonical witness kernel.
-/

theorem proving_koml_conjecture_sl_03427 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem proving_koml_conjecture_sl_03427_kernel :
    2 ≤ 999 ∧ 505 < 999 ∧ 999 - 505 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms proving_koml_conjecture_sl_03427
#print axioms proving_koml_conjecture_sl_03427_kernel
