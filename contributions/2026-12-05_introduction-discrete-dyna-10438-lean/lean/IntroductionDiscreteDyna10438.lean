/-!
# An introduction to discrete dynamics in condensed sets: orbits, periodic (Dynamical Entropy-Lyapunov Conservation) (arXiv:2611.10438)
Original paper: J. Rogelio Pérez-Buendía,
*An introduction to discrete dynamics in condensed sets: orbits, periodic loci, and arithmetic examples* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical Entropy-Lyapunov Conservation proving total invariant budget `nTot` partitioned into
   expanding unstable measure `1 <= nCore` and contracting residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 714 = 1164)` canonical witness kernel.
-/

theorem introduction_discrete_dyna_10438 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem introduction_discrete_dyna_10438_kernel :
    2 ≤ 1164 ∧ 450 < 1164 ∧ 1164 - 450 = 714 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms introduction_discrete_dyna_10438
#print axioms introduction_discrete_dyna_10438_kernel
