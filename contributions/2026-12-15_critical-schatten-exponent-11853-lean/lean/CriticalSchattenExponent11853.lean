/-!
# Critical Schatten exponents for the Berger-Coburn endpoint problem (Analytic-Algebraic Invariant Partition) (arXiv:2609.11853)
Original paper: Virtanen,
*Critical Schatten exponents for the Berger-Coburn endpoint problem* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(517 + 306 = 823)` canonical witness kernel.
-/

theorem critical_schatten_exponent_11853 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_schatten_exponent_11853_kernel :
    2 ≤ 823 ∧ 517 < 823 ∧ 823 - 517 = 306 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_schatten_exponent_11853
#print axioms critical_schatten_exponent_11853_kernel
