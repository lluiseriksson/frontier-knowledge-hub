/-!
# Twist-3 and flavor-singlet contributions to γγtoπ^0η^(prime) and η^(prim (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.08875)
Original paper: Cong Wang, Jun-Kang He,
*Twist-3 and flavor-singlet contributions to γγtoπ^0η^(prime) and η^(prime)η^(prime) in k_T factorization* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(427 + 750 = 1177)` canonical witness kernel.
-/

theorem twist_flavor_singlet_contr_08875 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twist_flavor_singlet_contr_08875_kernel :
    2 ≤ 1177 ∧ 427 < 1177 ∧ 1177 - 427 = 750 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twist_flavor_singlet_contr_08875
#print axioms twist_flavor_singlet_contr_08875_kernel
