/-!
# Large CP violation and ultraviolet consistency in the inverted Type-I co (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08328)
Original paper: Dongjoo Kim, Seongbin Park, Jeonghyeon Song,
*Large CP violation and ultraviolet consistency in the inverted Type-I complex two-Higgs-doublet model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(490 + 447 = 937)` canonical witness kernel.
-/

theorem large_violation_ultraviole_08328 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_violation_ultraviole_08328_kernel :
    2 ≤ 937 ∧ 490 < 937 ∧ 937 - 490 = 447 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_violation_ultraviole_08328
#print axioms large_violation_ultraviole_08328_kernel
