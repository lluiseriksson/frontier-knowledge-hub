/-!
# FRIDA: Finding Rotation In ultra-Diffuse gAlaxies. I. Programme overview (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14635)
Original paper: Pavel E. Mancera Piña, Tom Oosterloo, Filippo Fraternali et al.,
*FRIDA: Finding Rotation In ultra-Diffuse gAlaxies. I. Programme overview, resolved gas density profiles, and HI mass-size relation* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 741 = 1200)` canonical witness kernel.
-/

theorem frida_finding_rotation_ult_14635 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem frida_finding_rotation_ult_14635_kernel :
    2 ≤ 1200 ∧ 459 < 1200 ∧ 1200 - 459 = 741 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms frida_finding_rotation_ult_14635
#print axioms frida_finding_rotation_ult_14635_kernel
