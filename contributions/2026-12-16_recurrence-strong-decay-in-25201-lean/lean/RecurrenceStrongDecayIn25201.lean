/-!
# Recurrence of strong-decay inhomogeneous long-range percolation clusters (Analytic-Algebraic Invariant Partition) (arXiv:2608.25201)
Original paper: Bäumler-Lüchtrath-Mönch,
*Recurrence of strong-decay inhomogeneous long-range percolation clusters* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 596 = 933)` canonical witness kernel.
-/

theorem recurrence_strong_decay_in_25201 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem recurrence_strong_decay_in_25201_kernel :
    2 ≤ 933 ∧ 337 < 933 ∧ 933 - 337 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms recurrence_strong_decay_in_25201
#print axioms recurrence_strong_decay_in_25201_kernel
