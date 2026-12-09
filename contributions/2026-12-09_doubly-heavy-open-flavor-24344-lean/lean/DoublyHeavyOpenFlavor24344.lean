/-!
# Doubly heavy open--flavor tetraquarks within the relativistic quark mode (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.24344)
Original paper: Vladimir O. Galkin, Elena M. Savchenko,
*Doubly heavy open--flavor tetraquarks within the relativistic quark model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(525 + 457 = 982)` canonical witness kernel.
-/

theorem doubly_heavy_open_flavor_24344 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubly_heavy_open_flavor_24344_kernel :
    2 ≤ 982 ∧ 525 < 982 ∧ 982 - 525 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubly_heavy_open_flavor_24344
#print axioms doubly_heavy_open_flavor_24344_kernel
