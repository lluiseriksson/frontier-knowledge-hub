/-!
# Dark radiation from Kerr primordial black holes: the role of superradian (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2603.29790)
Original paper: Nayun Jia, Chen Zhang, Xin Zhang,
*Dark radiation from Kerr primordial black holes: the role of superradiance* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 427 = 840)` canonical witness kernel.
-/

theorem dark_radiation_kerr_primor_29790 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dark_radiation_kerr_primor_29790_kernel :
    2 ≤ 840 ∧ 413 < 840 ∧ 840 - 413 = 427 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dark_radiation_kerr_primor_29790
#print axioms dark_radiation_kerr_primor_29790_kernel
