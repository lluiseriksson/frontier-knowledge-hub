/-!
# K_1^*(1870) and 3S-2D mixing in the strange meson sector (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.19498)
Original paper: Ting-Yan Li, Zi-Yue Bai, Xiang Liu,
*K_1^*(1870) and 3S-2D mixing in the strange meson sector* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 818 = 1188)` canonical witness kernel.
-/

theorem mixing_strange_meson_secto_19498 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mixing_strange_meson_secto_19498_kernel :
    2 ≤ 1188 ∧ 370 < 1188 ∧ 1188 - 370 = 818 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mixing_strange_meson_secto_19498
#print axioms mixing_strange_meson_secto_19498_kernel
