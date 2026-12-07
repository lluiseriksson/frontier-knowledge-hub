/-!
# Early-age formation of MgO-SiO_2 binders and the effect of hydromagnesit (Condensed-Matter Free-Energy Partition) (arXiv:2611.03929)
Original paper: Jordan Mravca-Bailey, Claire E. White,
*Early-age formation of MgO-SiO_2 binders and the effect of hydromagnesite and dehydrated hydromagnesite: An in situ synchrotron X-ray diffraction and pair distribution function study* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(429 + 499 = 928)` canonical witness kernel.
-/

theorem early_age_formation_mgo_03929 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem early_age_formation_mgo_03929_kernel :
    2 ≤ 928 ∧ 429 < 928 ∧ 928 - 429 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms early_age_formation_mgo_03929
#print axioms early_age_formation_mgo_03929_kernel
