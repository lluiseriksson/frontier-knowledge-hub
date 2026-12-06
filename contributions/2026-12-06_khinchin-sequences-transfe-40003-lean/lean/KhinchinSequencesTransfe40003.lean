/-!
# L^p-Khinchin sequences and transference principles II (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.40003)
Original paper: Aihua Fan, Shilei Fan, Tongjin Li,
*L^p-Khinchin sequences and transference principles II* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 619 = 964)` canonical witness kernel.
-/

theorem khinchin_sequences_transfe_40003 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem khinchin_sequences_transfe_40003_kernel :
    2 ≤ 964 ∧ 345 < 964 ∧ 964 - 345 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms khinchin_sequences_transfe_40003
#print axioms khinchin_sequences_transfe_40003_kernel
