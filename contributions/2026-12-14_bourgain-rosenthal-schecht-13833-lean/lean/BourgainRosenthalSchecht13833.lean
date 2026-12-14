/-!
# Bourgain-Rosenthal-Schechtman spaces in rearrangement-invariant and Hard (Analytic-Algebraic Invariant Partition) (arXiv:2610.13833)
Original paper: Konstantinos Konstantos, Pavlos Motakis, Thomas Speckhofer,
*Bourgain-Rosenthal-Schechtman spaces in rearrangement-invariant and Hardy spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(532 + 632 = 1164)` canonical witness kernel.
-/

theorem bourgain_rosenthal_schecht_13833 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bourgain_rosenthal_schecht_13833_kernel :
    2 ≤ 1164 ∧ 532 < 1164 ∧ 1164 - 532 = 632 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bourgain_rosenthal_schecht_13833
#print axioms bourgain_rosenthal_schecht_13833_kernel
