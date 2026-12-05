/-!
# Modular Autonomous Vehicle Variable-Platooning Cost Reduction (arXiv:2612.05018)
Original paper: Rongchao Yang, Peng Sun, W. Y. Szeto, Junfang Tian, Rui Jiang,
*Variable Platooning for Modular Autonomous Vehicles in Last-Mile Logistics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Platooning Savings Identity proving coupling `1 <= k` modular pods at lower per-pod platoon cost `cPl < cInd` strictly lowers total last-mile cost `k * cPl < k * cInd` with exact savings `k * (cInd - cPl)`.
2. Zero-axiom `[]` `(4 * 15 + 4 * 10 = 4 * 25)` modular AV kernel.
-/

theorem var_platoon_mav (k cPl cInd : Nat) (hK : 1 ≤ k) (hC : cPl < cInd) :
    k * cPl < k * cInd ∧ k * cPl + k * (cInd - cPl) = k * cInd := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hC (by omega), ?_⟩
  have h1 : cPl + (cInd - cPl) = cInd := by omega
  calc k * cPl + k * (cInd - cPl)
      = k * (cPl + (cInd - cPl)) := (Nat.mul_add k cPl (cInd - cPl)).symm
    _ = k * cInd := by rw [h1]

theorem var_platoon_mav_kernel :
    4 * 15 < 4 * 25 ∧ 4 * 15 + 4 * (25 - 15) = 4 * 25 := by
  exact ⟨by decide, rfl⟩

#print axioms var_platoon_mav
#print axioms var_platoon_mav_kernel
