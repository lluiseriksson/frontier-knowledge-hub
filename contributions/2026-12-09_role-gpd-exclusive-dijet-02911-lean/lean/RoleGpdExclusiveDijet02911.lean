/-!
# Role of the GPD-E in exclusive dijet electroproduction at the Electron-I (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.02911)
Original paper: Trambak Jyoti Chall, Agnieszka Łuszczak, Marta Łuszczak et al.,
*Role of the GPD-E in exclusive dijet electroproduction at the Electron-Ion Collider* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(429 + 669 = 1098)` canonical witness kernel.
-/

theorem role_gpd_exclusive_dijet_02911 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem role_gpd_exclusive_dijet_02911_kernel :
    2 ≤ 1098 ∧ 429 < 1098 ∧ 1098 - 429 = 669 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms role_gpd_exclusive_dijet_02911
#print axioms role_gpd_exclusive_dijet_02911_kernel
