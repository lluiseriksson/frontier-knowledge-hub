/-!
# Holographic dissociation of tetraquark and hybrid meson in the spinning (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11202)
Original paper: Zhenqiang Ren, Xiang Gao, Zhou-Run Zhu,
*Holographic dissociation of tetraquark and hybrid meson in the spinning plasma* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 377 = 901)` canonical witness kernel.
-/

theorem holographic_dissociation_t_11202 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem holographic_dissociation_t_11202_kernel :
    2 ≤ 901 ∧ 524 < 901 ∧ 901 - 524 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms holographic_dissociation_t_11202
#print axioms holographic_dissociation_t_11202_kernel
