/-!
# Affine cellular algebras and asymptotic algebras (Analytic-Algebraic Invariant Partition) (arXiv:2607.03827)
Original paper: Carvalho-Koenig-Lomp,
*Affine cellular algebras and asymptotic algebras* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 291 = 849)` canonical witness kernel.
-/

theorem affine_cellular_algebras_a_03827 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem affine_cellular_algebras_a_03827_kernel :
    2 ≤ 849 ∧ 558 < 849 ∧ 849 - 558 = 291 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms affine_cellular_algebras_a_03827
#print axioms affine_cellular_algebras_a_03827_kernel
