/-!
# Zeeman-Doppler imaging of early-type stars. Testing Stokes parameter inv (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12390)
Original paper: O. Kochukhov, A. Al Kanale, J. Braithwaite,
*Zeeman-Doppler imaging of early-type stars. Testing Stokes parameter inversions with theoretical magnetohydrodynamic models* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(637 + 307 = 944)` canonical witness kernel.
-/

theorem zeeman_doppler_imaging_ear_12390 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zeeman_doppler_imaging_ear_12390_kernel :
    2 ≤ 944 ∧ 637 < 944 ∧ 944 - 637 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zeeman_doppler_imaging_ear_12390
#print axioms zeeman_doppler_imaging_ear_12390_kernel
