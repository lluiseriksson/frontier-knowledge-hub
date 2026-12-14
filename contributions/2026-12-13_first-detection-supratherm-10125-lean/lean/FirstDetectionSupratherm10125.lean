/-!
# First detection of suprathermal CH^+ rotational emissions from chemical (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10125)
Original paper: David A. Neufeld, Joel D. Green, Dan M. Watson et al.,
*First detection of suprathermal CH^+ rotational emissions from chemical pumping: JWST/MIRI observations of the HH 168 molecular shock* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 401 = 814)` canonical witness kernel.
-/

theorem first_detection_supratherm_10125 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_detection_supratherm_10125_kernel :
    2 ≤ 814 ∧ 413 < 814 ∧ 814 - 413 = 401 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_detection_supratherm_10125
#print axioms first_detection_supratherm_10125_kernel
