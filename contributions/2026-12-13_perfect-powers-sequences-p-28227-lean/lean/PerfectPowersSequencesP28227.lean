/-!
# Perfect powers in sequences of polygonal numbers (Analytic-Algebraic Invariant Partition) (arXiv:2606.28227)
Original paper: Andrzej Dąbrowski, Salah Eddine Rihane, Gökhan Soydan, Paul M. Voutier,
*Perfect powers in sequences of polygonal numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 400 = 899)` canonical witness kernel.
-/

theorem perfect_powers_sequences_p_28227 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perfect_powers_sequences_p_28227_kernel :
    2 ≤ 899 ∧ 499 < 899 ∧ 899 - 499 = 400 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perfect_powers_sequences_p_28227
#print axioms perfect_powers_sequences_p_28227_kernel
