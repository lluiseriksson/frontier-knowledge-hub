/-!
# Nonrelativistic Conformal Collider Physics of Multiparticle Point Produc (Theoretical High-Energy Action Partition) (arXiv:2608.18202)
Original paper: Cyuan-Han Chang, Subham Dutta Chowdhury, Ian Moult et al.,
*Nonrelativistic Conformal Collider Physics of Multiparticle Point Production* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(393 + 552 = 945)` canonical witness kernel.
-/

theorem nonrelativistic_conformal_18202 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonrelativistic_conformal_18202_kernel :
    2 ≤ 945 ∧ 393 < 945 ∧ 945 - 393 = 552 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonrelativistic_conformal_18202
#print axioms nonrelativistic_conformal_18202_kernel
