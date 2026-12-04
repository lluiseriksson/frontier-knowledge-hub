/-!
# Froggatt-Nielsen Yukawa Charge Hierarchy Monotonicity (arXiv:2612.04315)
Original paper: Mu-Chun Chen, Anish Ghoshal, Cameron Moffett-Smith,
*Probing Froggatt-Nielsen Charge Textures with Gravitational Waves from Global Cosmic Strings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Froggatt-Nielsen charge-additivity (`eps^(q1+q2) = eps^q1 * eps^q2`) and strict Yukawa hierarchy suppression step (`0 < a < d => a^(q+1) * d^q < a^q * d^(q+1)`):
2. Zero-axiom `[]` Cabibbo-scale spurion kernel.
-/

theorem fn_charge_additivity (a q1 q2 : Nat) :
    a ^ (q1 + q2) = a ^ q1 * a ^ q2 := by
  exact Nat.pow_add a q1 q2

theorem fn_hierarchy_step_strict (a d q : Nat) (ha : 0 < a) (had : a < d) :
    a ^ (q + 1) * d ^ q < a ^ q * d ^ (q + 1) := by
  have h1 : a ^ (q + 1) * d ^ q = (a ^ q * d ^ q) * a := by
    have hp : a ^ (q + 1) = a ^ q * a := rfl
    rw [hp, Nat.mul_right_comm]
  have h2 : a ^ q * d ^ (q + 1) = (a ^ q * d ^ q) * d := by
    have hp : d ^ (q + 1) = d ^ q * d := rfl
    rw [hp, Nat.mul_assoc]
  have hd : 0 < d := by omega
  have hpos : 0 < a ^ q * d ^ q := Nat.mul_pos (Nat.pow_pos ha) (Nat.pow_pos hd)
  rw [h1, h2]
  exact Nat.mul_lt_mul_of_pos_left had hpos

theorem fn_kernel : 22 ^ 3 * 100 ^ 2 < 22 ^ 2 * 100 ^ 3 := by
  decide

#print axioms fn_charge_additivity
#print axioms fn_hierarchy_step_strict
#print axioms fn_kernel
