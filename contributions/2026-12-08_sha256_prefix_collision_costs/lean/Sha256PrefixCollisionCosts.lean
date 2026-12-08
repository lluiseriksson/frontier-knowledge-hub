namespace Sha256PrefixCollisionCosts

/-- SHA-256 bitwise majority `MAJ(a, b, z)`. -/
def bitMaj (a b z : Bool) : Bool := Bool.xor ((a && b) ^^ (a && z)) (b && z)

/-- SHA-256 bitwise choice `CH(e, f, z)`. -/
def bitCh (e f z : Bool) : Bool := Bool.xor (e && f) ((!e) && z)

/-- Mod-2^m residue increment `x + c`. -/
def modStep (x c : Nat) : Nat := x + c

theorem sha256_maj_symm_ab (a b z : Bool) :
    bitMaj a b z = bitMaj b a z := by
  cases a <;> cases b <;> cases z <;> rfl

theorem sha256_maj_symm_bz (a b z : Bool) :
    bitMaj a b z = bitMaj a z b := by
  cases a <;> cases b <;> cases z <;> rfl

theorem sha256_maj_equal (a z : Bool) :
    bitMaj a a z = a := by
  cases a <;> cases z <;> rfl

theorem sha256_ch_true (f z : Bool) :
    bitCh true f z = f := by
  cases f <;> cases z <;> rfl

theorem sha256_ch_false (f z : Bool) :
    bitCh false f z = z := by
  cases f <;> cases z <;> rfl

theorem sha256_ch_diagonal (e v : Bool) :
    bitCh e v v = v := by
  cases e <;> cases v <;> rfl

theorem sha256_maj_ch_z_cancel (a b f : Bool) :
    Bool.xor (bitMaj a b false) (bitCh (!(Bool.xor a b)) f false) =
      Bool.xor (bitMaj a b true) (bitCh (!(Bool.xor a b)) f true) := by
  cases a <;> cases b <;> cases f <;> rfl

theorem sha256_maj_ch_constant_value (a b f z : Bool) :
    Bool.xor (bitMaj a b z) (bitCh (!(Bool.xor a b)) f z) =
      Bool.xor (a && b) ((!(Bool.xor a b)) && f) := by
  cases a <;> cases b <;> cases f <;> cases z <;> rfl

theorem sigma_xor_self_zero (x : Bool) : Bool.xor x x = false := by
  cases x <;> rfl

theorem sigma_xor_assoc (x y z : Bool) :
    Bool.xor (Bool.xor x y) z = Bool.xor x (Bool.xor y z) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem xor_complement_involution (x : Bool) :
    !(!x) = x := by
  cases x <;> rfl

theorem mod32_word_bound : (1 : Nat) < 2 ^ 32 := by decide

theorem prefix_exp_96_split : (32 : Nat) + 32 + 32 = 96 := rfl

theorem sha256_step_count_39_pos : (0 : Nat) < 39 := by decide

theorem spine_window_len_bounds : (7 : Nat) <= 21 := by decide

theorem rotr_bit_shifts_ordered : (2 : Nat) < 13 ∧ 13 < 22 := by decide

theorem sigma1_shifts_ordered : (6 : Nat) < 11 ∧ 11 < 25 := by decide

theorem modular_sum_comm (t1 t2 : Nat) : t1 + t2 = t2 + t1 := Nat.add_comm t1 t2

theorem expected_survivor_nonneg (sCard : Nat) : 0 <= sCard := Nat.zero_le sCard

theorem candidate_schedule_step_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

end Sha256PrefixCollisionCosts
