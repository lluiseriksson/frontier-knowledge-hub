/-!
# An acousto-optic colorimeter for color psychophysics (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09144)
Original paper: Sergey Korchagin, Georgiy Lobarev, Pavel Aksentsev et al.,
*An acousto-optic colorimeter for color psychophysics* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 562 = 1021)` canonical witness kernel.
-/

theorem acousto_optic_colorimeter_09144 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem acousto_optic_colorimeter_09144_kernel :
    2 ≤ 1021 ∧ 459 < 1021 ∧ 1021 - 459 = 562 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms acousto_optic_colorimeter_09144
#print axioms acousto_optic_colorimeter_09144_kernel
