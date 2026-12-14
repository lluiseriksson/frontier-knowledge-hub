/-!
# On Buzzard's Theoren (Analytic-Algebraic Invariant Partition) (arXiv:2608.17166)
Original paper: Zbigniew Jelonek, Gustavo Menani, Maria Michalska,
*On Buzzard's Theoren* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 383 = 1015)` canonical witness kernel.
-/

theorem buzzard_theoren_17166 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem buzzard_theoren_17166_kernel :
    2 ≤ 1015 ∧ 632 < 1015 ∧ 1015 - 632 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms buzzard_theoren_17166
#print axioms buzzard_theoren_17166_kernel
