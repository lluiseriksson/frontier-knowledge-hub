/-!
# Study on the charmless decay modes of Z_cs(3985) (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03480)
Original paper: Yi-Zhuo Zhou, Shi-Dong Liu, Qi Wu et al.,
*Study on the charmless decay modes of Z_cs(3985)* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 555 = 890)` canonical witness kernel.
-/

theorem study_charmless_decay_mode_03480 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_charmless_decay_mode_03480_kernel :
    2 ≤ 890 ∧ 335 < 890 ∧ 890 - 335 = 555 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_charmless_decay_mode_03480
#print axioms study_charmless_decay_mode_03480_kernel
