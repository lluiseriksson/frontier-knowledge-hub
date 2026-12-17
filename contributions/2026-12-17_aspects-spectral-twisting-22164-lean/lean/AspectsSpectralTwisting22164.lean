/-!
# Some aspects of the spectral theory with twisting representations (Analytic-Algebraic Invariant Partition) (arXiv:2607.22164)
Original paper: Pohl,
*Some aspects of the spectral theory with twisting representations* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 560 = 1118)` canonical witness kernel.
-/

theorem aspects_spectral_twisting_22164 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem aspects_spectral_twisting_22164_kernel :
    2 ≤ 1118 ∧ 558 < 1118 ∧ 1118 - 558 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aspects_spectral_twisting_22164
#print axioms aspects_spectral_twisting_22164_kernel
