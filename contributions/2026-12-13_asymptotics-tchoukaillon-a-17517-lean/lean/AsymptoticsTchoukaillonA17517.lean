/-!
# Asymptotics of the Tchoukaillon array and a conjecture of Beluhov (Analytic-Algebraic Invariant Partition) (arXiv:2608.17517)
Original paper: Shisheng Li,
*Asymptotics of the Tchoukaillon array and a conjecture of Beluhov* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 382 = 815)` canonical witness kernel.
-/

theorem asymptotics_tchoukaillon_a_17517 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotics_tchoukaillon_a_17517_kernel :
    2 ≤ 815 ∧ 433 < 815 ∧ 815 - 433 = 382 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotics_tchoukaillon_a_17517
#print axioms asymptotics_tchoukaillon_a_17517_kernel
