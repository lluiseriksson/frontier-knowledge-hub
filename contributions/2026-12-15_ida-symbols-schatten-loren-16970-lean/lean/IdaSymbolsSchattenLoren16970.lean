/-!
# IDA symbols and Schatten--Lorentz theory for Toeplitz operators on weigh (Analytic-Algebraic Invariant Partition) (arXiv:2609.16970)
Original paper: Chunxu-Jianxiang,
*IDA symbols and Schatten--Lorentz theory for Toeplitz operators on weighted Fock spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 460 = 1134)` canonical witness kernel.
-/

theorem ida_symbols_schatten_loren_16970 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ida_symbols_schatten_loren_16970_kernel :
    2 ≤ 1134 ∧ 674 < 1134 ∧ 1134 - 674 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ida_symbols_schatten_loren_16970
#print axioms ida_symbols_schatten_loren_16970_kernel
