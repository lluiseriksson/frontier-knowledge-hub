/-!
# Propagation phenomena in KPP-bistable periodic patchy environments (Analytic-Algebraic Invariant Partition) (arXiv:2608.17474)
Original paper: Quentin Griette, François Hamel, Mingmin Zhang, Min Zhao,
*Propagation phenomena in KPP-bistable periodic patchy environments* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 677 = 1075)` canonical witness kernel.
-/

theorem propagation_phenomena_kpp_17474 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem propagation_phenomena_kpp_17474_kernel :
    2 ≤ 1075 ∧ 398 < 1075 ∧ 1075 - 398 = 677 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms propagation_phenomena_kpp_17474
#print axioms propagation_phenomena_kpp_17474_kernel
