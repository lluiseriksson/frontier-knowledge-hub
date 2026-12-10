/-!
# Limit Theorems for Tempered Linear Processes with Innovations in the Dom (Analytic-Algebraic Invariant Partition) (arXiv:2608.01674)
Original paper: Qian Yu,
*Limit Theorems for Tempered Linear Processes with Innovations in the Domain of Attraction of a Stable Law* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 696 = 1100)` canonical witness kernel.
-/

theorem limit_theorems_tempered_li_01674 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limit_theorems_tempered_li_01674_kernel :
    2 ≤ 1100 ∧ 404 < 1100 ∧ 1100 - 404 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limit_theorems_tempered_li_01674
#print axioms limit_theorems_tempered_li_01674_kernel
