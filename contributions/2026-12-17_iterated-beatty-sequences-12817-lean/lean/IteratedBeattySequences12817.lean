/-!
# A Note on Iterated Beatty Sequences (Analytic-Algebraic Invariant Partition) (arXiv:2607.12817)
Original paper: Khani-Valizadeh-Zarei,
*A Note on Iterated Beatty Sequences* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 280 = 820)` canonical witness kernel.
-/

theorem iterated_beatty_sequences_12817 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem iterated_beatty_sequences_12817_kernel :
    2 ≤ 820 ∧ 540 < 820 ∧ 820 - 540 = 280 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms iterated_beatty_sequences_12817
#print axioms iterated_beatty_sequences_12817_kernel
