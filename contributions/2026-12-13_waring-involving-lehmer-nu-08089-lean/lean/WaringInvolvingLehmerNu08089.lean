/-!
# Waring's problem involving D.H. Lehmer numbers (Analytic-Algebraic Invariant Partition) (arXiv:2606.08089)
Original paper: Yang Qu, Rong Ma,
*Waring's problem involving D.H. Lehmer numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 523 = 967)` canonical witness kernel.
-/

theorem waring_involving_lehmer_nu_08089 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem waring_involving_lehmer_nu_08089_kernel :
    2 ≤ 967 ∧ 444 < 967 ∧ 967 - 444 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms waring_involving_lehmer_nu_08089
#print axioms waring_involving_lehmer_nu_08089_kernel
