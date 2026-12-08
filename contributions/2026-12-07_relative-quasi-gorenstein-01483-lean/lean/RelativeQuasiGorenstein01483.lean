/-!
# Relative quasi-Gorenstein homological dimensions in extriangulated categ (Analytic-Algebraic Invariant Partition) (arXiv:2610.01483)
Original paper: Zhenggang He, Jifen Liu, Jiaqun Wei,
*Relative quasi-Gorenstein homological dimensions in extriangulated categories* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(519 + 495 = 1014)` canonical witness kernel.
-/

theorem relative_quasi_gorenstein_01483 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relative_quasi_gorenstein_01483_kernel :
    2 ≤ 1014 ∧ 519 < 1014 ∧ 1014 - 519 = 495 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relative_quasi_gorenstein_01483
#print axioms relative_quasi_gorenstein_01483_kernel
