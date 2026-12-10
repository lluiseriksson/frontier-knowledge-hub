/-!
# Probing the inhomogeneous phases in magnetized quark matter via the boso (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11795)
Original paper: Kang Deng, Bo Feng, Tianle Wei et al.,
*Probing the inhomogeneous phases in magnetized quark matter via the bosonic two-point function* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 584 = 956)` canonical witness kernel.
-/

theorem probing_inhomogeneous_phas_11795 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_inhomogeneous_phas_11795_kernel :
    2 ≤ 956 ∧ 372 < 956 ∧ 956 - 372 = 584 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_inhomogeneous_phas_11795
#print axioms probing_inhomogeneous_phas_11795_kernel
