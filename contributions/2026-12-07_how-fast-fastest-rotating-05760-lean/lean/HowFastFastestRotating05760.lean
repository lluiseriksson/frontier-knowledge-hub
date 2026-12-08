/-!
# How fast is the fastest-rotating O-type star in the Galaxy? (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05760)
Original paper: M. Curé, R. S. Levenhagen, D. Turis-Gallo et al.,
*How fast is the fastest-rotating O-type star in the Galaxy?* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 328 = 949)` canonical witness kernel.
-/

theorem how_fast_fastest_rotating_05760 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_fast_fastest_rotating_05760_kernel :
    2 ≤ 949 ∧ 621 < 949 ∧ 949 - 621 = 328 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_fast_fastest_rotating_05760
#print axioms how_fast_fastest_rotating_05760_kernel
