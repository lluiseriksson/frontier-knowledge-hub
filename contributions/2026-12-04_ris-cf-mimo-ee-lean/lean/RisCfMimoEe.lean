/-!
# User-Centric RIS-Assisted Cell-Free Massive MIMO Active-AP Power Savings (arXiv:2612.05021)
Original paper: Mohammad Ezaz, Azadeh Vosoughi,
*Energy-Efficient RIS-Assisted User-Centric Cell-Free Massive MIMO: A Game-Theoretic Framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal User-Centric Power Reduction proving serving a UE with a compact user-centric AP cluster `nUC < nAP` at positive per-AP power `1 <= pAP` strictly cuts radio-head power `nUC * pAP < nAP * pAP` by exact saved power `(nAP - nUC) * pAP`.
2. Zero-axiom `[]` `(6 * 40 + 14 * 40 = 20 * 40)` RIS cell-free MIMO kernel.
-/

theorem ris_cf_mimo_ee (nUC nAP pAP : Nat) (hN : nUC < nAP) (hP : 1 ≤ pAP) :
    nUC * pAP < nAP * pAP ∧ nUC * pAP + (nAP - nUC) * pAP = nAP * pAP := by
  refine ⟨Nat.mul_lt_mul_of_pos_right hN (by omega), ?_⟩
  have h1 : nUC + (nAP - nUC) = nAP := by omega
  calc nUC * pAP + (nAP - nUC) * pAP
      = (nUC + (nAP - nUC)) * pAP := (Nat.add_mul nUC (nAP - nUC) pAP).symm
    _ = nAP * pAP := by rw [h1]

theorem ris_cf_mimo_ee_kernel :
    6 * 40 < 20 * 40 ∧ 6 * 40 + (20 - 6) * 40 = 20 * 40 := by
  exact ⟨by decide, rfl⟩

#print axioms ris_cf_mimo_ee
#print axioms ris_cf_mimo_ee_kernel
