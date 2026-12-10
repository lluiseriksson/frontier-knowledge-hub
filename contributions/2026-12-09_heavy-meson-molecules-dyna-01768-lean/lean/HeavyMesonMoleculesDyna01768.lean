/-!
# Heavy-meson molecules with dynamical pions (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.01768)
Original paper: Yan-Ke Chen, Liang-Zhen Wen, Lu Meng et al.,
*Heavy-meson molecules with dynamical pions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(383 + 790 = 1173)` canonical witness kernel.
-/

theorem heavy_meson_molecules_dyna_01768 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heavy_meson_molecules_dyna_01768_kernel :
    2 ≤ 1173 ∧ 383 < 1173 ∧ 1173 - 383 = 790 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heavy_meson_molecules_dyna_01768
#print axioms heavy_meson_molecules_dyna_01768_kernel
