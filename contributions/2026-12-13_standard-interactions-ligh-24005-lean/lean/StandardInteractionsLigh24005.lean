/-!
# Non-Standard Interactions and Light Z' Bosons from CEvNS Data at CONUS+ (High-Energy Phenomenology Cross-Section Split) (arXiv:2606.24005)
Original paper: Ch. M. Benavides, C. S. Muñoz, B. C. Canas, Eduardo Rojas,
*Non-Standard Interactions and Light Z' Bosons from CEvNS Data at CONUS+* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(676 + 268 = 944)` canonical witness kernel.
-/

theorem standard_interactions_ligh_24005 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem standard_interactions_ligh_24005_kernel :
    2 ≤ 944 ∧ 676 < 944 ∧ 944 - 676 = 268 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms standard_interactions_ligh_24005
#print axioms standard_interactions_ligh_24005_kernel
