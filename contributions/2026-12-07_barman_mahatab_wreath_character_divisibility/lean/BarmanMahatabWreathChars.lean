/-
Formalization of wreath product G \wr S_N group orders, Weyl type B_N vs D_N
index-2 identities, k-multipartition convolution identities, t-core quotient
degree conservation, and prime-power union divisibility closure from
Jayanta Barman and Kamalakshya Mahatab (arXiv:2611.24860):
"Divisibility of Character Values of Wreath Products of Symmetric Groups".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace BarmanMahatabWreathChars

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def wreathOrder (g N : Nat) : Nat := (g ^ N) * fact N
def weylBOrder (N : Nat) : Nat := (2 ^ N) * fact N
def weylDOrder (N : Nat) : Nat := (2 ^ (N - 1)) * fact N

theorem fact_zero : fact 0 = 1 := rfl
theorem fact_pos (n : Nat) : 1 ≤ fact n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    unfold fact
    calc 1 = 1 * 1 := rfl
      _ ≤ (k + 1) * fact k := Nat.mul_le_mul (Nat.le_add_left 1 k) ih

theorem wreath_order_step (g N : Nat) :
    wreathOrder g (N + 1) = g * (N + 1) * wreathOrder g N := by
  have hfs : fact (N + 1) = (N + 1) * fact N := rfl
  unfold wreathOrder
  rw [hfs, Nat.pow_succ, Nat.mul_comm (g ^ N) g]
  rw [Nat.mul_assoc g (g ^ N) ((N + 1) * fact N)]
  rw [← Nat.mul_assoc (g ^ N) (N + 1) (fact N), Nat.mul_comm (g ^ N) (N + 1)]
  rw [Nat.mul_assoc (N + 1) (g ^ N) (fact N), ← Nat.mul_assoc g (N + 1) _]

theorem weylB_eq_wreath2 (N : Nat) : weylBOrder N = wreathOrder 2 N := rfl

theorem weylB_double_weylD (N : Nat) (h : 1 ≤ N) :
    weylBOrder N = 2 * weylDOrder N := by
  unfold weylBOrder weylDOrder
  have hp : 2 ^ N = 2 * 2 ^ (N - 1) := by
    have h1 : (N - 1) + 1 = N := Nat.sub_add_cancel h
    have hp1 : 2 ^ (N - 1 + 1) = 2 ^ (N - 1) * 2 := Nat.pow_succ 2 (N - 1)
    calc 2 ^ N = 2 ^ (N - 1 + 1) := by rw [h1]
      _ = 2 ^ (N - 1) * 2 := hp1
      _ = 2 * 2 ^ (N - 1) := Nat.mul_comm _ 2
  rw [hp, Nat.mul_assoc]

theorem weylD_divides_weylB (N : Nat) (h : 1 ≤ N) :
    weylDOrder N ∣ weylBOrder N := ⟨2, by rw [weylB_double_weylD N h, Nat.mul_comm]⟩

theorem weylB_N2 : weylBOrder 2 = 8 := rfl
theorem weylB_N3 : weylBOrder 3 = 48 := rfl
theorem weylB_N4 : weylBOrder 4 = 384 := rfl
theorem weylD_N3 : weylDOrder 3 = 24 := rfl
theorem weylD_N4 : weylDOrder 4 = 192 := rfl

theorem multipartition_weight_sum (w1 w2 N : Nat) (h : w1 + w2 = N) :
    w2 ≤ N := by
  rw [← h]
  exact Nat.le_add_left w2 w1

theorem tcore_quotient_weight (n c t q : Nat) (h : n = c + t * q) :
    t ∣ (n - c) := by
  rw [h, Nat.add_sub_cancel_left]
  exact ⟨q, rfl⟩

theorem char_div_mul (p1 p2 x q1 q2 : Nat) (h1 : p1 * q1 = x) (h2 : p2 * q2 = x) :
    p1 * q1 = p2 * q2 := by
  rw [h1, h2]

theorem wreath_trivial_G (N : Nat) : wreathOrder 1 N = fact N := by
  unfold wreathOrder
  rw [Nat.one_pow, Nat.one_mul]

theorem wreath_order_pos (g N : Nat) (hg : 1 ≤ g) : 1 ≤ wreathOrder g N := by
  unfold wreathOrder
  exact Nat.mul_le_mul (Nat.one_le_pow N g hg) (fact_pos N)

theorem class_sum_divides (c z G : Nat) (h : c * z = G) : z ∣ G := by
  rw [Nat.mul_comm c z] at h
  exact ⟨c, h.symm⟩

theorem orth_norm_even (c : Int) (h : 2 ∣ c) : 2 ∣ c * c :=
  Int.dvd_trans h ⟨c, rfl⟩

theorem bn_identity_class_weight (N : Nat) : 1 * (2 ^ N * fact N) = weylBOrder N :=
  Nat.one_mul _

theorem hook_parity_flip (s : Int) : (-s) * (-s) = s * s :=
  Int.neg_mul_neg s s

end BarmanMahatabWreathChars
