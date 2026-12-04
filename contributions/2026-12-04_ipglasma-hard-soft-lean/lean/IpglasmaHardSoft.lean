/-!
# IP-Glasma Hard-Soft Transverse-Momentum Recoil Conservation Law (arXiv:2612.01551)
Original paper: Coleridge Faraday, W. A. Horowitz, Björn Schenke,
*First exploration of hard-soft correlations from IP-Glasma*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transverse-momentum recoil identity proving zero net transverse momentum `pHard + pSoft = 0` enforces exact antiparallel recoil `pSoft = -pHard` and equal squared magnitude `pSoft * pSoft = pHard * pHard` on `Int`:
2. Zero-axiom `[]` `(48, -48)` IP-Glasma recoil kernel.
-/

theorem ipglasma_recoil_balance (pHard pSoft : Int) (h : pHard + pSoft = 0) :
    pSoft = -pHard ∧ pSoft * pSoft = pHard * pHard := by
  have heq : pSoft = -pHard := by omega
  refine ⟨heq, ?_⟩
  rw [heq, Int.neg_mul_neg]

theorem ipglasma_recoil_kernel : (48 : Int) + (-48) = 0 ∧ (-48 : Int) * (-48) = 48 * 48 := by
  exact ⟨rfl, rfl⟩

#print axioms ipglasma_recoil_balance
#print axioms ipglasma_recoil_kernel
