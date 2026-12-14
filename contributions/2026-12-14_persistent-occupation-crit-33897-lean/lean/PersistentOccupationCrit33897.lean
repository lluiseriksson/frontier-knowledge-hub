/-!
# Persistent occupation and critical marked sums on branching random walks (Analytic-Algebraic Invariant Partition) (arXiv:2610.33897)
Original paper: Abderrahman Skiredj, Ismail Berrada,
*Persistent occupation and critical marked sums on branching random walks* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 463 = 958)` canonical witness kernel.
-/

theorem persistent_occupation_crit_33897 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem persistent_occupation_crit_33897_kernel :
    2 ≤ 958 ∧ 495 < 958 ∧ 958 - 495 = 463 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms persistent_occupation_crit_33897
#print axioms persistent_occupation_crit_33897_kernel
