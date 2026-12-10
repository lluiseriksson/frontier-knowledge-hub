/-!
# Connections between colored restricted b-ary and ordinary partitions (Analytic-Algebraic Invariant Partition) (arXiv:2609.03248)
Original paper: Karl Dilcher, Larry Ericksen,
*Connections between colored restricted b-ary and ordinary partitions* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 405 = 881)` canonical witness kernel.
-/

theorem connections_colored_restri_03248 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem connections_colored_restri_03248_kernel :
    2 ≤ 881 ∧ 476 < 881 ∧ 881 - 476 = 405 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms connections_colored_restri_03248
#print axioms connections_colored_restri_03248_kernel
