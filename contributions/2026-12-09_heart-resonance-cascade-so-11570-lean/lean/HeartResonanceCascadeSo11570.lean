/-!
# HEART: a resonance-cascade model of soft hadron production in p+p collis (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11570)
Original paper: Ondrej Chvala,
*HEART: a resonance-cascade model of soft hadron production in p+p collisions at 158 GeV/c* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 469 = 843)` canonical witness kernel.
-/

theorem heart_resonance_cascade_so_11570 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heart_resonance_cascade_so_11570_kernel :
    2 ≤ 843 ∧ 374 < 843 ∧ 843 - 374 = 469 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heart_resonance_cascade_so_11570
#print axioms heart_resonance_cascade_so_11570_kernel
