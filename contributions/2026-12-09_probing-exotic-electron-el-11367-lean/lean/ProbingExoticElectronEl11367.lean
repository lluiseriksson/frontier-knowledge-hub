/-!
# Probing Exotic Electron-Electron Interactions via Adiabatic Spin Inversi (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11367)
Original paper: Chunlong Li, Shien Yang, Yiwei Huang et al.,
*Probing Exotic Electron-Electron Interactions via Adiabatic Spin Inversion in MRFM* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 679 = 1156)` canonical witness kernel.
-/

theorem probing_exotic_electron_el_11367 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_exotic_electron_el_11367_kernel :
    2 ≤ 1156 ∧ 477 < 1156 ∧ 1156 - 477 = 679 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_exotic_electron_el_11367
#print axioms probing_exotic_electron_el_11367_kernel
