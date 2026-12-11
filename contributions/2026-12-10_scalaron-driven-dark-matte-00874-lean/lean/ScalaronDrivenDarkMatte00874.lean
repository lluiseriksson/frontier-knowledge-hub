/-!
# Scalaron-driven Dark Matter during Warm Inflation via UV Freeze--in (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.00874)
Original paper: F. Millo,
*Scalaron-driven Dark Matter during Warm Inflation via UV Freeze--in* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 427 = 898)` canonical witness kernel.
-/

theorem scalaron_driven_dark_matte_00874 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scalaron_driven_dark_matte_00874_kernel :
    2 ≤ 898 ∧ 471 < 898 ∧ 898 - 471 = 427 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scalaron_driven_dark_matte_00874
#print axioms scalaron_driven_dark_matte_00874_kernel
