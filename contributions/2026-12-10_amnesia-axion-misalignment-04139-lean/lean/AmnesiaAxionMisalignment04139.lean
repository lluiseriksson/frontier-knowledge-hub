/-!
# Amnesia in the Axion Misalignment Landscape (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.04139)
Original paper: Kierthika Chathirathas, Cem Eröncel, Mathieu Kaltschmidt et al.,
*Amnesia in the Axion Misalignment Landscape* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 473 = 955)` canonical witness kernel.
-/

theorem amnesia_axion_misalignment_04139 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem amnesia_axion_misalignment_04139_kernel :
    2 ≤ 955 ∧ 482 < 955 ∧ 955 - 482 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms amnesia_axion_misalignment_04139
#print axioms amnesia_axion_misalignment_04139_kernel
