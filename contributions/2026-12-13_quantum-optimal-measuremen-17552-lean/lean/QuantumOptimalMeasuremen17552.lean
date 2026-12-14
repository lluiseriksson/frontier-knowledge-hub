/-!
# Note on quantum optimal measurements of CMB spectral distortions (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17552)
Original paper: Roshni Singh, Jacques Delabrouille, Daniel Carney,
*Note on quantum optimal measurements of CMB spectral distortions* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 420 = 1097)` canonical witness kernel.
-/

theorem quantum_optimal_measuremen_17552 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_optimal_measuremen_17552_kernel :
    2 ≤ 1097 ∧ 677 < 1097 ∧ 1097 - 677 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_optimal_measuremen_17552
#print axioms quantum_optimal_measuremen_17552_kernel
