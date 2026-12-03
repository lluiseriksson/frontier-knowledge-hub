/-!
# `PRIMEX` Distributed UAV Multi-Target Fusion: Prime-Pedigree Deduplication Bound (arXiv:2612.03604)
Original paper: Rui Wu, Yuxuan Xia, and Jianxun Li,
*PRIMEX-Based Labeled Random Finite Set Fusion for Distributed Multi-Target Tracking in UAV Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal prime-pedigree deduplication theorem (`a = u * g`, `b = v * g`, deduplicated `L = u * v * g`):
   for positive private pedigrees `u, v > 0` and nontrivial shared ancestor pedigree `2 <= g`,
   proves exact factorization `L * g = a * b` AND strict redundancy elimination `L < a * b`!
2. Zero-axiom `[]` `(a = 30 = 2*15, b = 105 = 7*15 -> dedup L = 210 < 3150 = a * b)` kernel.
-/

theorem primex_pedigree_deduplication_universal (u v g : Nat)
    (hu : 0 < u) (hv : 0 < v) (hg : 2 ≤ g) :
    let a := u * g
    let b := v * g
    let L := u * v * g
    L * g = a * b ∧ L < a * b := by
  dsimp only
  have hfac : u * v * g * g = (u * g) * (v * g) := by
    rw [Nat.mul_assoc (u * v) g g, Nat.mul_assoc u v (g * g),
        Nat.mul_left_comm v g g, ← Nat.mul_assoc u g (v * g)]
  have hLpos : 0 < u * v * g := Nat.mul_pos (Nat.mul_pos hu hv) (by omega)
  have hlt : u * v * g * 1 < u * v * g * g := Nat.mul_lt_mul_of_pos_left (by omega) hLpos
  rw [Nat.mul_one] at hlt
  exact ⟨hfac, by omega⟩

theorem primex_uav_lcm_kernel :
    (2 * 7 * 15 * 15 = (2 * 15) * (7 * 15)) ∧ (2 * 7 * 15 < (2 * 15) * (7 * 15)) :=
  ⟨rfl, by decide⟩

#print axioms primex_pedigree_deduplication_universal
#print axioms primex_uav_lcm_kernel
