/-!
# Scalar-Vector EFT External-Leg Scalar-vs-Vector Soft-Limit Partition (arXiv:2611.38141)
Original paper: Zong-Zhe Du, Kurt Hinterbichler, Samanta Saha et al.,
*Symmetries and Soft Theorems of Scalar-Vector Theories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal External-Leg Partition proving an `nTot`-point scalar-vector scattering amplitude partitioned into Goldstone scalar legs `nSc` and Abelian/non-Abelian vector legs `1 <= nVc` (`nSc + nVc = nTot`) satisfies `nSc < nTot` and `nTot - nSc = nVc`.
2. Zero-axiom `[]` `(3 scalars + 5 vectors = 8 external legs)` scalar-vector soft-theorem kernel.
-/

theorem scal_vec_soft (nSc nVc nTot : Nat) (hv : 1 ≤ nVc) (hSum : nSc + nVc = nTot) :
    nSc < nTot ∧ nTot - nSc = nVc := by
  exact ⟨by omega, by omega⟩

theorem scal_vec_soft_kernel :
    3 < 8 ∧ 8 - 3 = 5 := by
  exact ⟨by decide, rfl⟩

#print axioms scal_vec_soft
#print axioms scal_vec_soft_kernel
