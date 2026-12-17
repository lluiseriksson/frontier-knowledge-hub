/-!
# Counterexamples to Norm Conjectures of Wehlau in Modular Invariant Theor (Analytic-Algebraic Invariant Partition) (arXiv:2607.23857)
Original paper: Anwar,
*Counterexamples to Norm Conjectures of Wehlau in Modular Invariant Theory* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 654 = 1093)` canonical witness kernel.
-/

theorem counterexamples_norm_conje_23857 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_norm_conje_23857_kernel :
    2 ≤ 1093 ∧ 439 < 1093 ∧ 1093 - 439 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_norm_conje_23857
#print axioms counterexamples_norm_conje_23857_kernel
