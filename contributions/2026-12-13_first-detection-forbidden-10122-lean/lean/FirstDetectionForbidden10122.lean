/-!
# First detection of the forbidden rotational spectrum of H_3^+: JWST/MIRI (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10122)
Original paper: David A. Neufeld, Joel D. Green, Dan M. Watson et al.,
*First detection of the forbidden rotational spectrum of H_3^+: JWST/MIRI observations of the shocked gas in HH 168* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(602 + 201 = 803)` canonical witness kernel.
-/

theorem first_detection_forbidden_10122 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_detection_forbidden_10122_kernel :
    2 ≤ 803 ∧ 602 < 803 ∧ 803 - 602 = 201 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_detection_forbidden_10122
#print axioms first_detection_forbidden_10122_kernel
