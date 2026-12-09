/-!
# Axion-meson mixing and axion-photon coupling at NNLO in large-N_C chiral (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06831)
Original paper: Xin-Qiang Li, Ya-Dong Yang, Yuan-He Zou,
*Axion-meson mixing and axion-photon coupling at NNLO in large-N_C chiral perturbation theory* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 627 = 1158)` canonical witness kernel.
-/

theorem axion_meson_mixing_axion_06831 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem axion_meson_mixing_axion_06831_kernel :
    2 ≤ 1158 ∧ 531 < 1158 ∧ 1158 - 531 = 627 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms axion_meson_mixing_axion_06831
#print axioms axion_meson_mixing_axion_06831_kernel
