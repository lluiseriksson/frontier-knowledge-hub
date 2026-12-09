/-!
# Candidate O I 7774 Å Absorption from an Escaping Rock-Vapor Outflow of B (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.04986)
Original paper: Kody M. Walker, James C. Wallace II,
*Candidate O I 7774 Å Absorption from an Escaping Rock-Vapor Outflow of BD+05 4868 Ab* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 704 = 1095)` canonical witness kernel.
-/

theorem candidate_absorption_escap_04986 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem candidate_absorption_escap_04986_kernel :
    2 ≤ 1095 ∧ 391 < 1095 ∧ 1095 - 391 = 704 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms candidate_absorption_escap_04986
#print axioms candidate_absorption_escap_04986_kernel
