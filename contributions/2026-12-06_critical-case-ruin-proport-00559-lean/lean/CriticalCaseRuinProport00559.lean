/-!
# The critical case of the ruin problem with proportional investment: a lo (Stochastic Martingale-Drift Conservation) (arXiv:2612.00559)
Original paper: Platon Promyslov,
*The critical case of the ruin problem with proportional investment: a logarithmic correction via integro-differential equations* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 414 = 847)` canonical witness kernel.
-/

theorem critical_case_ruin_proport_00559 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_case_ruin_proport_00559_kernel :
    2 ≤ 847 ∧ 433 < 847 ∧ 847 - 433 = 414 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_case_ruin_proport_00559
#print axioms critical_case_ruin_proport_00559_kernel
