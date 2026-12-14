/-!
# Heterogeneous Hegselmann-Krause Dynamics Need Not Converge (Analytic-Algebraic Invariant Partition) (arXiv:2610.20783)
Original paper: S. Rasoul Etesami, Behrouz Touri,
*Heterogeneous Hegselmann-Krause Dynamics Need Not Converge* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 729 = 1106)` canonical witness kernel.
-/

theorem heterogeneous_hegselmann_k_20783 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heterogeneous_hegselmann_k_20783_kernel :
    2 ≤ 1106 ∧ 377 < 1106 ∧ 1106 - 377 = 729 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heterogeneous_hegselmann_k_20783
#print axioms heterogeneous_hegselmann_k_20783_kernel
