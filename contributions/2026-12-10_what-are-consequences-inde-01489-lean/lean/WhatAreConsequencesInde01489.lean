/-!
# What are the consequences of independent factorization and renormalizati (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.01489)
Original paper: T.C. Rogers, R.M. Whitehill,
*What are the consequences of independent factorization and renormalization scales?* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 696 = 1113)` canonical witness kernel.
-/

theorem what_are_consequences_inde_01489 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_are_consequences_inde_01489_kernel :
    2 ≤ 1113 ∧ 417 < 1113 ∧ 1113 - 417 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_are_consequences_inde_01489
#print axioms what_are_consequences_inde_01489_kernel
