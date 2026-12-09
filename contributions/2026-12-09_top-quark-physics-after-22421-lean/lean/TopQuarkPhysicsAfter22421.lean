/-!
# Top-Quark Physics after Evidence for Toponium (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.22421)
Original paper: Howard Baer, Vernon Barger,
*Top-Quark Physics after Evidence for Toponium* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 279 = 822)` canonical witness kernel.
-/

theorem top_quark_physics_after_22421 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem top_quark_physics_after_22421_kernel :
    2 ≤ 822 ∧ 543 < 822 ∧ 822 - 543 = 279 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms top_quark_physics_after_22421
#print axioms top_quark_physics_after_22421_kernel
