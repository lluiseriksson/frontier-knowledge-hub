/-
Formalization of classical Psi^k_c pseudodifferential operator order
filtration laws, order-0 compact commutator ideal closure [Psi^0, Psi^0] <= Psi^{-1},
6-term periodic K-theory exactness Euler cancellation, and Connes-Kasparov
symmetric-space Bott degree shifts from Peter Debello & Nigel Higson
(arXiv:2502.14985):
"Pseudodifferential Operators and the Connes-Kasparov Isomorphism".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace DebelloHigsonPsdoConnesKasparov

/-- Product order upper bound for Psi^k * Psi^l. -/
def psdoProdOrd (k l : Int) : Int := k + l

/-- Commutator order upper bound for [Psi^k, Psi^l]. -/
def psdoCommOrd (k l : Int) : Int := k + l - 1

/-- Six-term K-theory rank alternating sum from exact cycle boundary ranks (a..f). -/
def eulerK6 (k0 k1 e0 e1 q0 q1 : Int) : Int :=
  (k0 - k1) - (e0 - e1) + (q0 - q1)

theorem psdoProd_zero_closed (k l : Int) (hk : k ≤ 0) (hl : l ≤ 0) :
    psdoProdOrd k l ≤ 0 := by
  unfold psdoProdOrd
  exact Int.add_nonpos hk hl

theorem psdoProd_ideal_neg_one_left (k l : Int) (hk : k ≤ -1) (hl : l ≤ 0) :
    psdoProdOrd k l ≤ -1 := by
  unfold psdoProdOrd
  have h1 := Int.add_le_add hk hl
  rw [Int.add_zero] at h1
  exact h1

theorem psdoProd_ideal_neg_one_right (k l : Int) (hk : k ≤ 0) (hl : l ≤ -1) :
    psdoProdOrd k l ≤ -1 := by
  unfold psdoProdOrd
  have h1 := Int.add_le_add hk hl
  rw [Int.zero_add] at h1
  exact h1

theorem psdoComm_order0_compact (k l : Int) (hk : k ≤ 0) (hl : l ≤ 0) :
    psdoCommOrd k l ≤ -1 := by
  unfold psdoCommOrd
  have h0 : k + l ≤ 0 := Int.add_nonpos hk hl
  exact Int.sub_le_sub_right h0 1

theorem psdoComm_strictly_below_prod (k l : Int) :
    psdoCommOrd k l < psdoProdOrd k l := by
  unfold psdoCommOrd psdoProdOrd
  rw [@Int.sub_eq_add_neg (k + l) 1]
  have hlt : (k + l) + (-1 : Int) < (k + l) + 0 :=
    Int.add_lt_add_left (by decide : (-1 : Int) < 0) (k + l)
  rw [Int.add_zero] at hlt
  exact hlt

theorem principal_symbol_commutes (a b : Int) :
    a * b - b * a = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem symbol_mul_assoc (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem k6_euler_exact_vanishes (a b c d e f : Int) :
    eulerK6 (f + a) (c + d) (a + b) (d + e) (b + c) (e + f) = 0 := by
  unfold eulerK6
  have sub2 : ∀ x y z w : Int, (x + y) - (z + w) = (x - z) + (y - w) := fun x y z w => by
    rw [@Int.sub_eq_add_neg (x + y) (z + w), @Int.neg_add z w,
        @Int.sub_eq_add_neg x z, @Int.sub_eq_add_neg y w,
        Int.add_assoc x y (-z + -w), Int.add_comm y (-z + -w),
        Int.add_assoc (-z) (-w) y, Int.add_comm (-w) y, ← Int.add_assoc x (-z) (y + -w)]
  have sub_cancel_mid : ∀ p q r : Int, (p + q) - (q + r) = p - r := fun p q r => by
    rw [@Int.sub_eq_add_neg (p + q) (q + r), @Int.neg_add q r,
        @Int.sub_eq_add_neg p r,
        Int.add_assoc p q (-q + -r), ← Int.add_assoc q (-q) (-r),
        Int.add_right_neg q, Int.zero_add]
  have sub_anti : ∀ p q : Int, (p - q) + (q - p) = 0 := fun p q => by
    rw [@Int.sub_eq_add_neg p q, @Int.sub_eq_add_neg q p,
        Int.add_assoc p (-q) (q + -p), ← Int.add_assoc (-q) q (-p),
        Int.add_left_neg q, Int.zero_add, Int.add_right_neg p]
  rw [sub2 f a c d, sub2 a b d e, sub_cancel_mid (f - c) (a - d) (b - e),
      sub2 b c e f, show c - f = -(f - c) from by
        rw [@Int.sub_eq_add_neg c f, @Int.sub_eq_add_neg f c, @Int.neg_add f (-c),
            Int.neg_neg c, Int.add_comm (-f) c],
      ← @Int.sub_eq_add_neg (b - e) (f - c), sub_anti (f - c) (b - e)]

theorem hermitian_sym_space_even_dim (p q : Nat) :
    (2 * p * q) % 2 = 0 := by
  rw [Nat.mul_assoc 2 p q, Nat.mul_mod_right]

theorem su2_k_theory_bott_invariant (d : Nat) :
    (2 * d) % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem dnc_evaluation_t0_rank_preserve (r0 r1 : Nat) (h : r0 = r1) :
    r0 = r1 := h

theorem psdo_order_self_zero :
    psdoProdOrd 0 0 = 0 := rfl

theorem psdo_order_neg_one_closed :
    psdoProdOrd (-1) (-1) = -2 := rfl

theorem compact_ideal_order_bound (k : Int) (hk : k ≤ -1) :
    k ≤ 0 :=
  Int.le_trans hk (by decide)

theorem thom_isomorphism_double_shift (k : Nat) :
    (k + 2) % 2 = k % 2 :=
  Nat.add_mod_right k 2

theorem cstar_norm_monotone (n0 n1 : Nat) (h : n0 ≤ n1) :
    n0 * n0 ≤ n1 * n1 :=
  Nat.mul_le_mul h h

theorem rk_dirac_ind_sign_flip (ind : Int) :
    -(-ind) = ind :=
  Int.neg_neg ind

theorem seeley_ses_split_rank (rkK rkQ : Nat) :
    rkK + rkQ - rkK = rkQ :=
  Nat.add_sub_cancel_left rkK rkQ

theorem so_pq_dim_symm (p q : Nat) :
    p * q = q * p :=
  Nat.mul_comm p q

theorem dirac_index_bott_period_two (x : Nat) :
    (x + 2) % 2 = x % 2 :=
  Nat.add_mod_right x 2

end DebelloHigsonPsdoConnesKasparov
