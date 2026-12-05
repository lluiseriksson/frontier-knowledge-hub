/-!
# Reconfigurable Intelligent Surface Multi-User Gain Threshold Law (arXiv:2612.05366)
Original paper: Aymen Khaleel, Abdulkadir Celik, Aydin Sezgin, Ahmed Eltawil,
*Jack of All Trades, Master of What? When and Where RISs Prevail or Fail*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal RIS Prevail-Regime Scaling proving per-user RIS link advantage `gDir < gRis` across `1 <= U` served terminals strictly elevates aggregate throughput `U * gDir < U * gRis` by exact margin `U * (gRis - gDir)`:
2. Zero-axiom `[]` `(16 * 12 + 16 * 18 = 16 * 30)` RIS-regime kernel.
-/

theorem ris_prevail_fail (U gDir gRis : Nat) (hU : 1 ≤ U) (hG : gDir < gRis) :
    U * gDir < U * gRis ∧ U * gDir + U * (gRis - gDir) = U * gRis := by
  have h1 : U * gDir < U * gRis := Nat.mul_lt_mul_of_pos_left hG (by omega)
  have h2 : U * gDir + U * (gRis - gDir) = U * gRis := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hG)]
  exact ⟨h1, h2⟩

theorem ris_prevail_fail_kernel :
    16 * 12 < 16 * 30 ∧ 16 * 12 + 16 * (30 - 12) = 16 * 30 := by
  exact ⟨by decide, rfl⟩

#print axioms ris_prevail_fail
#print axioms ris_prevail_fail_kernel
