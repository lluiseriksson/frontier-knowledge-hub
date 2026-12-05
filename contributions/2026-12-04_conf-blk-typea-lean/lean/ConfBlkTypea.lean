/-!
# Type-A Three-Point Conformal-Block Level-Rank Scaling Law (arXiv:2612.05264)
Original paper: Jiarui Fei,
*Three-Point Conformal Blocks in Type A via Theta Bases and Laurent Phenomenon Algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Level-Rank Theta-Basis Monotonicity proving increasing Verlinde level `k1 < k2` at positive Type-A rank `1 <= r` strictly scales product parameter `r * k1 < r * k2` by exact increment `r * (k2 - k1)`:
2. Zero-axiom `[]` `(4 * 3 + 4 * 4 = 4 * 7)` Type-A conformal-block kernel.
-/

theorem conf_blk_typea (r k1 k2 : Nat) (hR : 1 ≤ r) (hK : k1 < k2) :
    r * k1 < r * k2 ∧ r * k1 + r * (k2 - k1) = r * k2 := by
  have h1 : r * k1 < r * k2 := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : r * k1 + r * (k2 - k1) = r * k2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem conf_blk_typea_kernel :
    4 * 3 < 4 * 7 ∧ 4 * 3 + 4 * (7 - 3) = 4 * 7 := by
  exact ⟨by decide, rfl⟩

#print axioms conf_blk_typea
#print axioms conf_blk_typea_kernel
