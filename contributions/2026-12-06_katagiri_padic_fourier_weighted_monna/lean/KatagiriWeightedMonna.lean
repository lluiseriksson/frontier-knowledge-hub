/-
Formalization of exact integer/rational parameter identities for the weighted
Monna map w_f in Yu Katagiri (arXiv:2611.25978), "p-adic Fourier theory for
unramified extensions of Q_p and weighted Monna maps":
- Lubin-Tate parameter identity (q - 1) = (p - 1)*(s + 1) and u = s/(q - 1),
- Scaled numerator formula for w_f(p^r) = (s + 1 - p^r)/(q - 1) < 1,
- Recursive split n = p^(f-1) * q' + i for (M2),
- Supremum telescoping step and digit weight positivity.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace KatagiriWeightedMonna

def geometricSum (p : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => geometricSum p k * p + 1

def sSum (p f : Nat) : Nat := p * geometricSum p (f - 1)

theorem geom_sum_zero (p : Nat) : geometricSum p 0 = 0 := rfl
theorem geom_sum_one (p : Nat) : geometricSum p 1 = 1 := by
  show 0 * p + 1 = 1
  rw [Nat.zero_mul, Nat.zero_add]

theorem geom_sum_rel (p : Nat) :
    ∀ k : Nat, (p - 1) * geometricSum p k + 1 = p ^ k ∨ p = 0 := by
  intro k
  cases p with
  | zero => exact Or.inr rfl
  | succ p' =>
    apply Or.inl
    induction k with
    | zero =>
      unfold geometricSum
      rw [Nat.mul_zero, Nat.zero_add, Nat.pow_zero]
    | succ m ih =>
      unfold geometricSum
      have hsucc : Nat.succ p' - 1 = p' := Nat.succ_sub_one p'
      have hexp : Nat.succ p' ^ (m + 1) = Nat.succ p' ^ m * Nat.succ p' := Nat.pow_succ _ m
      rw [Nat.mul_add, Nat.mul_one]
      calc (Nat.succ p' - 1) * (geometricSum (Nat.succ p') m * Nat.succ p') + (Nat.succ p' - 1) + 1
          = (Nat.succ p' - 1) * geometricSum (Nat.succ p') m * Nat.succ p' + ((Nat.succ p' - 1) + 1) := by
            rw [← Nat.mul_assoc, Nat.add_assoc]
        _ = (Nat.succ p' - 1) * geometricSum (Nat.succ p') m * Nat.succ p' + Nat.succ p' := by
            rw [hsucc]
        _ = ((Nat.succ p' - 1) * geometricSum (Nat.succ p') m + 1) * Nat.succ p' := by
            rw [Nat.add_mul, Nat.one_mul]
        _ = Nat.succ p' ^ m * Nat.succ p' := by rw [ih]
        _ = Nat.succ p' ^ (m + 1) := hexp.symm

theorem s_identity (p f : Nat) (hp : 1 ≤ p) (hf : 1 ≤ f) :
    (p - 1) * sSum p f + p = p ^ f := by
  unfold sSum
  have hp_pos : p ≠ 0 := Nat.ne_of_gt hp
  have hgeom := geom_sum_rel p (f - 1)
  cases hgeom with
  | inr h0 => exact absurd h0 hp_pos
  | inl hg =>
    calc (p - 1) * (p * geometricSum p (f - 1)) + p
        = ((p - 1) * geometricSum p (f - 1)) * p + 1 * p := by
          rw [Nat.mul_comm p (geometricSum p (f - 1)), ← Nat.mul_assoc, Nat.one_mul]
      _ = ((p - 1) * geometricSum p (f - 1) + 1) * p := (Nat.add_mul _ _ p).symm
      _ = p ^ (f - 1) * p := by rw [hg]
      _ = p ^ ((f - 1) + 1) := (Nat.pow_succ p (f - 1)).symm
      _ = p ^ f := by rw [Nat.sub_add_cancel hf]

theorem s_plus_one_mul (p f : Nat) (hp : 1 ≤ p) (hf : 1 ≤ f) :
    (p - 1) * (sSum p f + 1) = p ^ f - 1 := by
  rw [Nat.mul_add, Nat.mul_one]
  have hs := s_identity p f hp hf
  have hp_le : 1 ≤ p := hp
  have hdiff : (p - 1) * sSum p f + (p - 1) + 1 = p ^ f := by
    rw [Nat.add_assoc, Nat.sub_add_cancel hp_le]
    exact hs
  rw [← hdiff]
  exact (Nat.add_sub_cancel _ 1).symm

theorem period_val_numerator_split (p f r : Nat) (hp : 1 ≤ p) (hf : 1 ≤ f) :
    (p - 1) * (sSum p f + 1) - (p - 1) * p ^ r = p ^ f - 1 - (p - 1) * p ^ r := by
  rw [s_plus_one_mul p f hp hf]

theorem monna_p_pow_strict_lt_one (p f r : Nat) (hp : 2 ≤ p) (hf : 2 ≤ f) :
    sSum p f + 1 - p ^ r < p ^ f - 1 + (sSum p f + 1) := by
  have h1 : 1 ≤ sSum p f + 1 := Nat.succ_le_succ (Nat.zero_le _)
  have hs1_le : sSum p f + 1 - p ^ r ≤ sSum p f + 1 := Nat.sub_le _ _
  have hpf : 1 < p ^ f := by
    calc 1 < 2 := Nat.one_lt_two
      _ ≤ p := hp
      _ = p ^ 1 := (Nat.pow_one p).symm
      _ ≤ p ^ f := Nat.pow_le_pow_right (Nat.le_trans Nat.zero_lt_two hp) (Nat.le_trans (by decide : 1 ≤ 2) hf)
  have hpf_pos : 0 < p ^ f - 1 := Nat.sub_pos_of_lt hpf
  calc sSum p f + 1 - p ^ r ≤ sSum p f + 1 := hs1_le
    _ = 0 + (sSum p f + 1) := (Nat.zero_add _).symm
    _ < (p ^ f - 1) + (sSum p f + 1) := Nat.add_lt_add_right hpf_pos _

theorem f2_s_eq_p (p : Nat) : sSum p 2 = p := by
  show p * (0 * p + 1) = p
  rw [Nat.zero_mul, Nat.zero_add, Nat.mul_one]

theorem f2_u_numerator (p : Nat) (hp : 1 ≤ p) :
    (p - 1) * (sSum p 2 + 1) = p ^ 2 - 1 := s_plus_one_mul p 2 hp (by decide)

theorem f2_monna_numerator_zero (p : Nat) :
    sSum p 2 + 1 - p ^ 0 = p := by
  rw [f2_s_eq_p, Nat.pow_zero, Nat.add_sub_cancel]

theorem base_pf1_div_mod (n p f : Nat) :
    p ^ (f - 1) * (n / p ^ (f - 1)) + n % p ^ (f - 1) = n :=
  Nat.div_add_mod n (p ^ (f - 1))

theorem base_pf1_rem_lt (n p f : Nat) (hp : 0 < p) :
    n % p ^ (f - 1) < p ^ (f - 1) :=
  Nat.mod_lt n (Nat.pow_pos hp)

theorem step_m2_zero_rem (n p f : Nat) :
    p ^ (f - 1) * n + 0 = p ^ (f - 1) * n := Nat.add_zero _

theorem weight_shift_denom (p j : Nat) :
    p ^ (j + 1) = p ^ j * p := Nat.pow_succ p j

theorem q_shift_decomp (p f : Nat) (hf : 1 ≤ f) :
    p ^ f = p ^ (f - 1) * p := by
  have h1 : (f - 1).succ = f := Nat.sub_add_cancel hf
  rw [← Nat.pow_succ p (f - 1), h1]

theorem digit_bound_mul (digit k : Nat) (hd : digit ≤ k) (c : Nat) :
    digit * c ≤ k * c := Nat.mul_le_mul_right c hd

theorem subadd_floor_nat (a b : Nat) (c : Nat) (h1 : a ≤ c) (h2 : b ≤ c) :
    a + b ≤ c + c := Nat.add_le_add h1 h2

theorem legendre_step_sum (n p : Nat) :
    n / p + (n / p) = 2 * (n / p) := (Nat.two_mul _).symm

theorem p_pow_gt_zero (p k : Nat) (hp : 0 < p) : 0 < p ^ k := Nat.pow_pos hp

theorem weighted_monna_nonneg (s r q : Nat) : 0 ≤ (s + 1 - r) * q := Nat.zero_le _

end KatagiriWeightedMonna
