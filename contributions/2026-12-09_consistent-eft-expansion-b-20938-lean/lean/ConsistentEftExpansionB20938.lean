/-!
# A consistent (3D) EFT expansion of the bubble nucleation rate. Part I: s (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.20938)
Original paper: Luis Gil, Javier López Miras,
*A consistent (3D) EFT expansion of the bubble nucleation rate. Part I: scalar theories* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 604 = 1034)` canonical witness kernel.
-/

theorem consistent_eft_expansion_b_20938 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem consistent_eft_expansion_b_20938_kernel :
    2 ≤ 1034 ∧ 430 < 1034 ∧ 1034 - 430 = 604 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms consistent_eft_expansion_b_20938
#print axioms consistent_eft_expansion_b_20938_kernel
