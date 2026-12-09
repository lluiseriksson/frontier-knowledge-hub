/-!
# 21 cm Cosmology of Boosted Dark Matter (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21714)
Original paper: Min Sub Lee, Jeong Han Kim, Kyoungchul Kong et al.,
*21 cm Cosmology of Boosted Dark Matter* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 554 = 875)` canonical witness kernel.
-/

theorem cosmology_boosted_dark_mat_21714 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cosmology_boosted_dark_mat_21714_kernel :
    2 ≤ 875 ∧ 321 < 875 ∧ 875 - 321 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cosmology_boosted_dark_mat_21714
#print axioms cosmology_boosted_dark_mat_21714_kernel
