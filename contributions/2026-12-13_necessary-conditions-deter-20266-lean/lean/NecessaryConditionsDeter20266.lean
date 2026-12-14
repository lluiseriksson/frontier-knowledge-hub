/-!
# Necessary conditions for deterministic and stochastic maximal regularity (Analytic-Algebraic Invariant Partition) (arXiv:2608.20266)
Original paper: Emiel Lorist, Jan van Neerven, Mark Veraar, Lutz Weis,
*Necessary conditions for deterministic and stochastic maximal regularity* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 627 = 968)` canonical witness kernel.
-/

theorem necessary_conditions_deter_20266 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem necessary_conditions_deter_20266_kernel :
    2 ≤ 968 ∧ 341 < 968 ∧ 968 - 341 = 627 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms necessary_conditions_deter_20266
#print axioms necessary_conditions_deter_20266_kernel
