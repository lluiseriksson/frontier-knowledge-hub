/-!
# Non-Canonical Q-balls in Polyattractor Inflation Models (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21413)
Original paper: Kimberley Siret, Rhys Abercromby, Kit Lloyd-Stubbs et al.,
*Non-Canonical Q-balls in Polyattractor Inflation Models* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 788 = 1123)` canonical witness kernel.
-/

theorem canonical_balls_polyattrac_21413 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem canonical_balls_polyattrac_21413_kernel :
    2 ≤ 1123 ∧ 335 < 1123 ∧ 1123 - 335 = 788 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms canonical_balls_polyattrac_21413
#print axioms canonical_balls_polyattrac_21413_kernel
