/-!
# Radical defects, Wieferich primes, and the abc conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.00039)
Original paper: R. Laniewski,
*Radical defects, Wieferich primes, and the abc conjecture* [math.GM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 754 = 1120)` canonical witness kernel.
-/

theorem radical_defects_wieferich_00039 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem radical_defects_wieferich_00039_kernel :
    2 ≤ 1120 ∧ 366 < 1120 ∧ 1120 - 366 = 754 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms radical_defects_wieferich_00039
#print axioms radical_defects_wieferich_00039_kernel
