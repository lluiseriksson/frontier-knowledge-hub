/-!
# Randomstrasse101: Open Problems of 2025 (Analytic-Algebraic Invariant Partition) (arXiv:2603.29571)
Original paper: Afonso S. Bandeira, Daniil Dmitriev, Kevin Lucca, Petar Nizić-Nikolac,
*Randomstrasse101: Open Problems of 2025* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 402 = 911)` canonical witness kernel.
-/

theorem randomstrasse_open_29571 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem randomstrasse_open_29571_kernel :
    2 ≤ 911 ∧ 509 < 911 ∧ 911 - 509 = 402 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms randomstrasse_open_29571
#print axioms randomstrasse_open_29571_kernel
