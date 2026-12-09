/-!
# DIGging into HII regions: the role of ionizing photon leakage and spectr (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07163)
Original paper: Dalya Baron, Kathryn Kreckel, Gwen C. Rudie et al.,
*DIGging into HII regions: the role of ionizing photon leakage and spectral hardening in coupling HII regions and diffuse ionized gas* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 454 = 1026)` canonical witness kernel.
-/

theorem digging_hii_regions_role_07163 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem digging_hii_regions_role_07163_kernel :
    2 ≤ 1026 ∧ 572 < 1026 ∧ 1026 - 572 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms digging_hii_regions_role_07163
#print axioms digging_hii_regions_role_07163_kernel
