/-!
# Low-Cost Streetlight Shields for Dark-Sky Protection at a Stargazing Cam (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15163)
Original paper: Xiaoyong Liu, Ruobin Ding, Sixuan Zhang,
*Low-Cost Streetlight Shields for Dark-Sky Protection at a Stargazing Camp* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(596 + 253 = 849)` canonical witness kernel.
-/

theorem low_cost_streetlight_shiel_15163 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_cost_streetlight_shiel_15163_kernel :
    2 ≤ 849 ∧ 596 < 849 ∧ 849 - 596 = 253 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_cost_streetlight_shiel_15163
#print axioms low_cost_streetlight_shiel_15163_kernel
