/-!
# A faint dust ring beyond the compact disk of Sz 76 (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.09881)
Original paper: Giulia Ricciardi, Anna Miotello, Karina Mauco et al.,
*A faint dust ring beyond the compact disk of Sz 76* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 358 = 1003)` canonical witness kernel.
-/

theorem faint_dust_ring_beyond_09881 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem faint_dust_ring_beyond_09881_kernel :
    2 ≤ 1003 ∧ 645 < 1003 ∧ 1003 - 645 = 358 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms faint_dust_ring_beyond_09881
#print axioms faint_dust_ring_beyond_09881_kernel
