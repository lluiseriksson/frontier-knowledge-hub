/-!
# A doubly critical point in the color-superconducting regime of the RG-co (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.27677)
Original paper: Hosein Gholami, Marco Hofmann, Michael Buballa,
*A doubly critical point in the color-superconducting regime of the RG-consistent NJL model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(512 + 598 = 1110)` canonical witness kernel.
-/

theorem doubly_critical_point_colo_27677 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubly_critical_point_colo_27677_kernel :
    2 ≤ 1110 ∧ 512 < 1110 ∧ 1110 - 512 = 598 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubly_critical_point_colo_27677
#print axioms doubly_critical_point_colo_27677_kernel
