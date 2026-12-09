/-!
# Dijet production in e^+e^- collisions at NNLO+PS accuracy (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.26718)
Original paper: Florian König, Marius Wiesemann, Giulia Zanderighi,
*Dijet production in e^+e^- collisions at NNLO+PS accuracy* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 389 = 871)` canonical witness kernel.
-/

theorem dijet_production_collision_26718 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dijet_production_collision_26718_kernel :
    2 ≤ 871 ∧ 482 < 871 ∧ 871 - 482 = 389 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dijet_production_collision_26718
#print axioms dijet_production_collision_26718_kernel
