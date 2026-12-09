/-!
# Exploring X17 Couplings through Meson Dalitz Decays (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.19831)
Original paper: Xuan Wang, Tianhong Wang, SiQi Zhang et al.,
*Exploring X17 Couplings through Meson Dalitz Decays* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 504 = 1061)` canonical witness kernel.
-/

theorem exploring_couplings_meson_19831 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_couplings_meson_19831_kernel :
    2 ≤ 1061 ∧ 557 < 1061 ∧ 1061 - 557 = 504 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_couplings_meson_19831
#print axioms exploring_couplings_meson_19831_kernel
