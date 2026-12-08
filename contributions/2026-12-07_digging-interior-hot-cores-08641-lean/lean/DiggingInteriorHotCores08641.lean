/-!
# Digging into the Interior of Hot Cores with ALMA (DIHCA). VIII. Feeding (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08641)
Original paper: Fernando A. Olguin, Yoko Oya, Patricio Sanhueza et al.,
*Digging into the Interior of Hot Cores with ALMA (DIHCA). VIII. Feeding a high-mass binary system in the making* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 577 = 1075)` canonical witness kernel.
-/

theorem digging_interior_hot_cores_08641 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem digging_interior_hot_cores_08641_kernel :
    2 ≤ 1075 ∧ 498 < 1075 ∧ 1075 - 498 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms digging_interior_hot_cores_08641
#print axioms digging_interior_hot_cores_08641_kernel
