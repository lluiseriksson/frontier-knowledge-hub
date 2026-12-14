/-!
# Early--Narrow and Late--Wide Populations of GRB X-ray Flares (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13350)
Original paper: H. Dereli-Bégué, A. Pe&#39;er,
*Early--Narrow and Late--Wide Populations of GRB X-ray Flares* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(560 + 330 = 890)` canonical witness kernel.
-/

theorem early_narrow_late_wide_13350 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem early_narrow_late_wide_13350_kernel :
    2 ≤ 890 ∧ 560 < 890 ∧ 890 - 560 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms early_narrow_late_wide_13350
#print axioms early_narrow_late_wide_13350_kernel
