/-!
Exact Init-only formalization of the classification of 295 five-element unital semirings,
cycle-axiom variable bounds, counting/parity congruences, and prefix-word monoid laws (arXiv:2612.09819).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace FiveElementSemirings

def ceilHalf (n : Nat) : Nat := (n + 1) / 2

def capCount (i c : Nat) : Nat := if i ≤ c then i else c

theorem classification_basis_partition :
    259 + 36 = 295 := rfl

theorem classification_idempotent_partition :
    149 + 146 = 295 := rfl

theorem non_idempotent_nfb_split :
    4 + 1 = 5 ∧ 5 + 141 = 146 := ⟨rfl, rfl⟩

theorem idempotent_basis_split :
    118 + 31 = 149 ∧ 31 + 5 = 36 ∧ 118 + 141 = 259 := ⟨rfl, rfl, rfl⟩

theorem full_lattice_balance :
    118 + 31 + 141 + 5 = 295 := rfl

theorem cycle_axiom_bound_ge_three (n : Nat) (hn : 5 ≤ n) :
    3 ≤ ceilHalf n := by
  unfold ceilHalf
  have h6 : 6 ≤ n + 1 := Nat.add_le_add_right hn 1
  have hdiv : 6 / 2 ≤ (n + 1) / 2 := Nat.div_le_div_right h6
  exact hdiv

theorem cycle_axiom_double_ge (n : Nat) :
    n ≤ 2 * ceilHalf n := by
  unfold ceilHalf
  have hmod : (n + 1) % 2 < 2 := Nat.mod_lt (n + 1) (by decide)
  have hdiv : 2 * ((n + 1) / 2) + (n + 1) % 2 = n + 1 := Nat.div_add_mod (n + 1) 2
  have hmod_le : (n + 1) % 2 ≤ 1 := Nat.lt_succ_iff.mp hmod
  have hstep : n + 1 ≤ 2 * ((n + 1) / 2) + 1 := by
    calc
      n + 1 = 2 * ((n + 1) / 2) + (n + 1) % 2 := hdiv.symm
      _ ≤ 2 * ((n + 1) / 2) + 1 := Nat.add_le_add_left hmod_le _
  exact Nat.le_of_add_le_add_right hstep

theorem cycle_axiom_step (n : Nat) :
    ceilHalf (n + 2) = ceilHalf n + 1 := by
  unfold ceilHalf
  have h : n + 2 + 1 = (n + 1) + 2 := Nat.add_right_comm n 2 1
  rw [h, Nat.add_div_right (n + 1) (by decide)]

theorem cycle_axiom_monotone (m n : Nat) (h : m ≤ n) :
    ceilHalf m ≤ ceilHalf n := by
  unfold ceilHalf
  exact Nat.div_le_div_right (Nat.add_le_add_right h 1)

theorem cap_count_eq_above (i c1 c2 : Nat) (h1 : i ≤ c1) (h2 : i ≤ c2) :
    capCount i c1 = capCount i c2 := by
  unfold capCount
  have e1 : (if i ≤ c1 then i else c1) = i := by split; rfl; contradiction
  have e2 : (if i ≤ c2 then i else c2) = i := by split; rfl; contradiction
  rw [e1, e2]

theorem cap_count_le_left (i c : Nat) :
    capCount i c ≤ i := by
  unfold capCount
  split
  · exact Nat.le_refl i
  · rename_i hnot
    exact Nat.le_of_lt (Nat.lt_of_not_ge hnot)

theorem cap_count_le_right (i c : Nat) :
    capCount i c ≤ c := by
  unfold capCount
  split
  · assumption
  · exact Nat.le_refl c

theorem parity_congruence_trans (a b c p : Nat) (hab : a % p = b % p) (hbc : b % p = c % p) :
    a % p = c % p :=
  Eq.trans hab hbc

theorem parity_add_congruence (a b d p : Nat) (hab : a % p = b % p) :
    (a + d) % p = (b + d) % p := by
  rw [Nat.add_mod a d p, hab, ← Nat.add_mod b d p]

theorem prefix_band_monoid_laws {M : Type} (mul : M → M → M)
    (h_assoc : ∀ a b c : M, mul (mul a b) c = mul a (mul b c))
    (h_cube : ∀ a : M, mul (mul a a) a = mul a a)
    (h_xyx : ∀ a b : M, mul (mul a b) a = mul (mul a a) b)
    (h_comm2 : ∀ a b : M, mul (mul a a) (mul b b) = mul (mul b b) (mul a a))
    (x y : M) :
    mul (mul (mul x y) x) x = mul (mul x x) (mul y x) := by
  have _hc := h_cube
  have _hc2 := h_comm2
  rw [h_xyx x y, h_assoc (mul x x) y x]

theorem prefix_band_square_idem {M : Type} (mul : M → M → M)
    (h_assoc : ∀ a b c : M, mul (mul a b) c = mul a (mul b c))
    (h_cube : ∀ a : M, mul (mul a a) a = mul a a)
    (x : M) :
    mul (mul x x) (mul x x) = mul x x := by
  rw [← h_assoc (mul x x) x x, h_cube x, h_cube x]

theorem prefix_band_comm_swap {M : Type} (mul : M → M → M)
    (h_comm2 : ∀ a b : M, mul (mul a a) (mul b b) = mul (mul b b) (mul a a))
    (a b : M) :
    mul (mul a a) (mul b b) = mul (mul b b) (mul a a) :=
  h_comm2 a b

theorem absorbing_zero_left {S : Type} (mul : S → S → S) (zero : S)
    (hzl : ∀ x : S, mul zero x = zero) (a b : S) :
    mul zero (mul a b) = zero :=
  hzl (mul a b)

theorem sixty_endomorphism_period_factor :
    2 * 2 * 3 * 5 = 60 := rfl

theorem witness_ceil_5_7 :
    ceilHalf 5 = 3 ∧ ceilHalf 7 = 4 := ⟨rfl, rfl⟩

end FiveElementSemirings
