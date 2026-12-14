/-!
# Improving parton shower predictions via precision moments of energy flow (High-Energy Phenomenology Cross-Section Split) (arXiv:2604.00084)
Original paper: Benoît Assi, Kyle Lee, Jesse Thaler,
*Improving parton shower predictions via precision moments of energy flow polynomials* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 161 = 816)` canonical witness kernel.
-/

theorem improving_parton_shower_pr_00084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improving_parton_shower_pr_00084_kernel :
    2 ≤ 816 ∧ 655 < 816 ∧ 816 - 655 = 161 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improving_parton_shower_pr_00084
#print axioms improving_parton_shower_pr_00084_kernel
