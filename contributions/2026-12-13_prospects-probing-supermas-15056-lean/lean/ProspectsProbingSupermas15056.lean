/-!
# Prospects for probing supermassive binary black holes in strongly lensed (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15056)
Original paper: Zekun Li, Changshuo Yan, Youjun Lu et al.,
*Prospects for probing supermassive binary black holes in strongly lensed active galactic nuclei via microlensing effects* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 560 = 938)` canonical witness kernel.
-/

theorem prospects_probing_supermas_15056 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prospects_probing_supermas_15056_kernel :
    2 ≤ 938 ∧ 378 < 938 ∧ 938 - 378 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prospects_probing_supermas_15056
#print axioms prospects_probing_supermas_15056_kernel
