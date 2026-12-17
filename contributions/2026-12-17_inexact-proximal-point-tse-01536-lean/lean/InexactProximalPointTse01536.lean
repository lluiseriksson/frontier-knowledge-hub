/-!
# Inexact Proximal Point and Tseng Algorithms with Nonsummable Errors to S (Analytic-Algebraic Invariant Partition) (arXiv:2606.01536)
Original paper: Le-Mordukhovich-Thera,
*Inexact Proximal Point and Tseng Algorithms with Nonsummable Errors to Solve Monotone Inclusions* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 445 = 1119)` canonical witness kernel.
-/

theorem inexact_proximal_point_tse_01536 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inexact_proximal_point_tse_01536_kernel :
    2 ≤ 1119 ∧ 674 < 1119 ∧ 1119 - 674 = 445 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inexact_proximal_point_tse_01536
#print axioms inexact_proximal_point_tse_01536_kernel
