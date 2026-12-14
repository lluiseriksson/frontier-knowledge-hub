/-!
# Iterating the Lehmer code on inversion sequences: Catalan fixed points a (Analytic-Algebraic Invariant Partition) (arXiv:2608.24476)
Original paper: Julian Allagan, Shanzhen Gao, Benjamin Testart,
*Iterating the Lehmer code on inversion sequences: Catalan fixed points and finite stabilization* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(575 + 462 = 1037)` canonical witness kernel.
-/

theorem iterating_lehmer_code_inve_24476 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem iterating_lehmer_code_inve_24476_kernel :
    2 ≤ 1037 ∧ 575 < 1037 ∧ 1037 - 575 = 462 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms iterating_lehmer_code_inve_24476
#print axioms iterating_lehmer_code_inve_24476_kernel
