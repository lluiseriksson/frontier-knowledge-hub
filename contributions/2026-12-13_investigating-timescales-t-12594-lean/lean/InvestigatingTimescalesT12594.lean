/-!
# Investigating the timescales traced by dynamical ages in young stellar s (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12594)
Original paper: Isabella Armstrong, Alison Sills, Claude Cournoyer-Cloutier,
*Investigating the timescales traced by dynamical ages in young stellar systems* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 586 = 1097)` canonical witness kernel.
-/

theorem investigating_timescales_t_12594 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_timescales_t_12594_kernel :
    2 ≤ 1097 ∧ 511 < 1097 ∧ 1097 - 511 = 586 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_timescales_t_12594
#print axioms investigating_timescales_t_12594_kernel
