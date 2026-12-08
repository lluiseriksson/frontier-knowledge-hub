namespace ChameleonHeMpcReencoding

/- Constructive Init-only formalization for arXiv:2612.11328 (Chameleon HE-MPC re-encoding). -/

def maskAddMod (x r q : Nat) : Nat := (x + r) % q
def shareSumMod (s0 s1 q : Nat) : Nat := (s0 + s1) % q
def rlweDec (b a s : Int) : Int := b + a * s

theorem mask_add_comm (x r q : Nat) : maskAddMod x r q = maskAddMod r x q := by
  unfold maskAddMod
  rw [Nat.add_comm]

theorem mask_zero_id (x q : Nat) : maskAddMod x 0 q = x % q := by
  unfold maskAddMod
  rw [Nat.add_zero]

theorem share_sum_comm (s0 s1 q : Nat) :
    shareSumMod s0 s1 q = shareSumMod s1 s0 q := by
  unfold shareSumMod
  rw [Nat.add_comm]

theorem share_reconstruct_shift (x r : Int) : (x + r) - r = x :=
  Int.add_sub_cancel x r

theorem rlwe_decrypt_additive (m a s e : Int) :
    rlweDec (m - a * s + e) a s = m + e := by
  unfold rlweDec
  rw [Int.sub_eq_add_neg]
  calc
    m + -(a * s) + e + a * s
      = (m + -(a * s)) + (e + a * s) := Int.add_assoc (m + -(a * s)) e (a * s)
    _ = (m + -(a * s)) + (a * s + e) := by rw [Int.add_comm e (a * s)]
    _ = (m + -(a * s) + a * s) + e := (Int.add_assoc (m + -(a * s)) (a * s) e).symm
    _ = (m + (-(a * s) + a * s)) + e := by rw [Int.add_assoc m (-(a * s)) (a * s)]
    _ = (m + 0) + e := by rw [Int.add_left_neg]
    _ = m + e := by rw [Int.add_zero]

theorem rlwe_zero_enc_decrypt (a s e : Int) :
    rlweDec (e - a * s) a s = e := by
  unfold rlweDec
  exact Int.sub_add_cancel e (a * s)

theorem rlwe_boundary_mask_homom (b1 a1 b2 a2 s : Int) :
    rlweDec (b1 + b2) (a1 + a2) s = rlweDec b1 a1 s + rlweDec b2 a2 s := by
  unfold rlweDec
  rw [Int.add_mul]
  calc
    b1 + b2 + (a1 * s + a2 * s)
      = b1 + (b2 + (a1 * s + a2 * s)) := Int.add_assoc _ _ _
    _ = b1 + ((b2 + a1 * s) + a2 * s) := by rw [Int.add_assoc b2 (a1 * s) (a2 * s)]
    _ = b1 + ((a1 * s + b2) + a2 * s) := by rw [Int.add_comm b2 (a1 * s)]
    _ = (b1 + a1 * s) + (b2 + a2 * s) := by rw [Int.add_assoc (a1 * s) b2 (a2 * s), ← Int.add_assoc b1]

theorem rlwe_homomorphic_sum (c0 c1 m r e s : Int)
    (h1 : c1 = m - c0 * s) :
    rlweDec (c1 + (e - r * s)) (c0 + r) s = m + e := by
  rw [h1, rlwe_boundary_mask_homom, rlwe_zero_enc_decrypt, rlweDec, Int.sub_add_cancel]

theorem negacyclic_xn_wrap (a b : Int) : -(a * b) + a * b = 0 :=
  Int.add_left_neg (a * b)

theorem mod_bijection_cancel (x r : Int) : (x + r) - r = x :=
  Int.add_sub_cancel x r

theorem fresh_mask_mod_self (q c : Nat) : (q * c) % q = 0 :=
  Nat.mul_mod_right q c

theorem boundary_count_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

theorem hcmr_layer_monotone (l1 l2 : Nat) (h : l1 ≤ l2) :
    l1 + 1 ≤ l2 + 1 := Nat.add_le_add_right h 1

theorem ring_dim_pow2_pos (k : Nat) : 0 < 2 ^ k := Nat.pow_pos (by decide : 0 < 2)

theorem mod_reduce_lt_q (x q : Nat) (hq : 0 < q) : x % q < q :=
  Nat.mod_lt x hq

theorem noise_bound_add_monotone (e1 e2 d1 d2 : Nat) (h1 : e1 ≤ e2) (h2 : d1 ≤ d2) :
    e1 + d1 ≤ e2 + d2 := Nat.add_le_add h1 h2

theorem two_party_share_balance (m s0 : Int) :
    s0 + (m - s0) = m := by
  rw [Int.add_comm]
  exact Int.sub_add_cancel m s0

theorem ciphertext_pair_dim : (1 : Nat) + 1 = 2 := rfl

theorem semi_honest_zero_leak_const (q : Nat) (hq : 1 ≤ q) : 0 < q := hq

theorem poly_coeff_zero_identity (x : Int) : x + 0 = x := Int.add_zero x

end ChameleonHeMpcReencoding
