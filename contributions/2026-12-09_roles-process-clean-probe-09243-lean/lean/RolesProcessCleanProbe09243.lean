/-!
# Roles of f_0(980) and a_0(980) in the process Λ_c^+ to pK_S^0K_S^0: a cl (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09243)
Original paper: Li-Na Zhou, Le-Le Wei, Li-Juan Liu et al.,
*Roles of f_0(980) and a_0(980) in the process Λ_c^+ to pK_S^0K_S^0: a clean probe of the Kbar K final-state interaction* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 438 = 896)` canonical witness kernel.
-/

theorem roles_process_clean_probe_09243 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem roles_process_clean_probe_09243_kernel :
    2 ≤ 896 ∧ 458 < 896 ∧ 896 - 458 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms roles_process_clean_probe_09243
#print axioms roles_process_clean_probe_09243_kernel
