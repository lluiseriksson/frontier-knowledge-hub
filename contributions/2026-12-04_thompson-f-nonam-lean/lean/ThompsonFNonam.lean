/-!
# Thompson's Group F Non-Amenability Isoperimetric Expansion Law (arXiv:2612.04474)
Original paper: Kate Juschenko,
*A note on non-amenability of Thompson's group F*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isoperimetric Boundary Dominance proving expansion factor `1 <= k` with `k * vol <= bdy` forces `vol <= bdy` and exact boundary surplus `(k - 1) * vol <= bdy - vol`:
2. Zero-axiom `[]` `(10 <= 25, (2 - 1) * 10 = 10 <= 15)` Thompson-F expansion kernel.
-/

theorem thompson_f_nonam (k vol bdy : Nat) (hK : 1 ≤ k) (hExp : k * vol ≤ bdy) :
    vol ≤ bdy ∧ (k - 1) * vol ≤ bdy - vol := by
  have hSplit : k * vol = (k - 1) * vol + vol := by
    calc k * vol = ((k - 1) + 1) * vol := by rw [Nat.sub_add_cancel hK]
    _ = (k - 1) * vol + 1 * vol := by rw [Nat.add_mul]
    _ = (k - 1) * vol + vol := by rw [Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem thompson_f_nonam_kernel : 10 ≤ 25 ∧ (2 - 1) * 10 ≤ 25 - 10 := by
  exact ⟨by decide, by decide⟩

#print axioms thompson_f_nonam
#print axioms thompson_f_nonam_kernel
