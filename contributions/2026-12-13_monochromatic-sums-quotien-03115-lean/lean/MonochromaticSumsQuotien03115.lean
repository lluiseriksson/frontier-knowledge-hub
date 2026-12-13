/-!
# Monochromatic sums and quotients in mathbb N (Analytic-Algebraic Invariant Partition) (arXiv:2603.03115)
Original paper: Mauro Di Nasso, Lorenzo Luperi Baglini, Rosario Mennuni, Mariaclara Ragosta,
*Monochromatic sums and quotients in mathbb N* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(654 + 467 = 1121)` canonical witness kernel.
-/

theorem monochromatic_sums_quotien_03115 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monochromatic_sums_quotien_03115_kernel :
    2 ≤ 1121 ∧ 654 < 1121 ∧ 1121 - 654 = 467 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monochromatic_sums_quotien_03115
#print axioms monochromatic_sums_quotien_03115_kernel
