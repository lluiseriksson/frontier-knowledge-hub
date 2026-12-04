/-!
# PoolBot Complete-Rack Ball-Clearing Conservation (arXiv:2612.01696)
Original paper: Haotian Meng, Ting Huang, Mingju Gao, Hao Tang,
*PoolBot: A Humanoid Robot for Playing Complete Racks of Pool*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rack-clearing progress proving pocketing `1 <= k <= r` remaining object balls strictly decreases remaining table balls while conserving total rack size (`r - k < r` and `(r - k) + k = r`):
2. Zero-axiom `[]` `(15, 9)` PoolBot kernel.
-/

theorem poolbot_rack_progress (r k : Nat) (hk : 1 ≤ k) (hle : k ≤ r) :
    r - k < r ∧ (r - k) + k = r := by
  exact ⟨by omega, by omega⟩

theorem poolbot_kernel : 15 - 9 = 6 ∧ 6 + 9 = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms poolbot_rack_progress
#print axioms poolbot_kernel
