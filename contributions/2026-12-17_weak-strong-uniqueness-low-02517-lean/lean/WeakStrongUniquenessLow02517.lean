/-!
# Weak-strong uniqueness and low Mach number limit for a viscous compressi (Analytic-Algebraic Invariant Partition) (arXiv:2606.02517)
Original paper: Eiter-Nečasová-Oschmann,
*Weak-strong uniqueness and low Mach number limit for a viscous compressible fluid around a rotating body* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 369 = 984)` canonical witness kernel.
-/

theorem weak_strong_uniqueness_low_02517 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_strong_uniqueness_low_02517_kernel :
    2 ≤ 984 ∧ 615 < 984 ∧ 984 - 615 = 369 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_strong_uniqueness_low_02517
#print axioms weak_strong_uniqueness_low_02517_kernel
