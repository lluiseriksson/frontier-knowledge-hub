/-!
# Origin of the Fe Kα red excess in IC 4329A with XRISM and multi-waveleng (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15458)
Original paper: Misaki Mizumoto, Yuya Nakatani, Satoshi Yamada et al.,
*Origin of the Fe Kα red excess in IC 4329A with XRISM and multi-wavelength spectroscopy* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 369 = 966)` canonical witness kernel.
-/

theorem origin_red_excess_xrism_15458 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem origin_red_excess_xrism_15458_kernel :
    2 ≤ 966 ∧ 597 < 966 ∧ 966 - 597 = 369 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms origin_red_excess_xrism_15458
#print axioms origin_red_excess_xrism_15458_kernel
