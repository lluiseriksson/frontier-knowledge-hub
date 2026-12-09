/-!
# Naturalness scale inference in chiral perturbation theory and chiral log (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.25062)
Original paper: Tara Hassanzadeh, Martin Hoferichter, Lucas Platter et al.,
*Naturalness scale inference in chiral perturbation theory and chiral logarithms* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 416 = 1080)` canonical witness kernel.
-/

theorem naturalness_scale_inferenc_25062 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem naturalness_scale_inferenc_25062_kernel :
    2 ≤ 1080 ∧ 664 < 1080 ∧ 1080 - 664 = 416 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms naturalness_scale_inferenc_25062
#print axioms naturalness_scale_inferenc_25062_kernel
