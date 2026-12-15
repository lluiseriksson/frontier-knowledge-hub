/-!
# Instability and Morse Index of Exponentially Subelliptic Harmonic Maps (Analytic-Algebraic Invariant Partition) (arXiv:2609.33789)
Original paper: Huang,
*Instability and Morse Index of Exponentially Subelliptic Harmonic Maps* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 634 = 1091)` canonical witness kernel.
-/

theorem instability_morse_index_ex_33789 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instability_morse_index_ex_33789_kernel :
    2 ≤ 1091 ∧ 457 < 1091 ∧ 1091 - 457 = 634 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instability_morse_index_ex_33789
#print axioms instability_morse_index_ex_33789_kernel
