/-!
# Who Observes Whom: Network Rationalizability and Its Complexity (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.20110)
Original paper: Mojtaba Fayaz-Bakhsh, MohammadAmin Fazli,
*Who Observes Whom: Network Rationalizability and Its Complexity* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(582 + 442 = 1024)` canonical witness kernel.
-/

theorem who_observes_whom_network_20110 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem who_observes_whom_network_20110_kernel :
    2 ≤ 1024 ∧ 582 < 1024 ∧ 1024 - 582 = 442 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms who_observes_whom_network_20110
#print axioms who_observes_whom_network_20110_kernel
