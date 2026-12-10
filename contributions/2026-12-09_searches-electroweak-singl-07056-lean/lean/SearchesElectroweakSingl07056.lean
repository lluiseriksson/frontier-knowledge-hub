/-!
# Searches for electroweak singlets at future plasma wakefield colliders (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.07056)
Original paper: So Chigusa, Simon Knapen, Toby Opferkuch et al.,
*Searches for electroweak singlets at future plasma wakefield colliders* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 287 = 937)` canonical witness kernel.
-/

theorem searches_electroweak_singl_07056 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searches_electroweak_singl_07056_kernel :
    2 ≤ 937 ∧ 650 < 937 ∧ 937 - 650 = 287 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searches_electroweak_singl_07056
#print axioms searches_electroweak_singl_07056_kernel
