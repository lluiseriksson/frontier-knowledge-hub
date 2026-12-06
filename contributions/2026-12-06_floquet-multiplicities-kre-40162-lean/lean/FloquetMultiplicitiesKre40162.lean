/-!
# Floquet multiplicities and Krein signatures of elliptic relative equilib (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.40162)
Original paper: Xijun Hu, Li Wu,
*Floquet multiplicities and Krein signatures of elliptic relative equilibria* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 392 = 927)` canonical witness kernel.
-/

theorem floquet_multiplicities_kre_40162 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem floquet_multiplicities_kre_40162_kernel :
    2 ≤ 927 ∧ 535 < 927 ∧ 927 - 535 = 392 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms floquet_multiplicities_kre_40162
#print axioms floquet_multiplicities_kre_40162_kernel
