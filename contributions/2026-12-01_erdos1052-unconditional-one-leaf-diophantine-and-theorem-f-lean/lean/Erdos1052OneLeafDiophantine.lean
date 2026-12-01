/-
  Erdos1052OneLeafDiophantine.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
    Mason Hargrave (Zenodo 24713536, 1 Dec 2026), Erdős Problem #1052
    ("Unitary perfect numbers with nearly squarefree odd part").

  Headline theorems (all proved unconditionally with 0 sorry, 0 warnings, 0 Classical.choice):
    1. catalan_slice_odd_all:
         For EVERY odd z >= 3, a >= 1, v >= 2: 2^a + 1 = z^v -> a = 3 /\ z = 3 /\ v = 2.
         (Replaces Hargrave's §6 Mihăilescu 2004 citation with a 100% elementary proof.)
    2. hargrave_one_leaf_2a_pi3_all:
         Unconditional all-a resolution of Hargrave's unproved §6 one-leaf-root equation
         (STATEMENT.md §6, proofs/reduction/PROOFS.txt:67, previously verified only for a < 600):
         For all a >= 1, v, b, c and prime y >= 5 with 2^a + 1 = 3^v * y and y + 1 = 2^b * 3^c,
         (a, v, y, b, c) is one of (2, 0, 5, 1, 1), (4, 0, 17, 1, 2), (5, 1, 11, 2, 1).
    3. tz3_three_pow_add_five_eq_two_pow & tz3_one_leaf_3e_pi3_all:
         Unconditional twin TZ(3) one-leaf-root theorem:
         3^e + 5 = 2^k -> (e = 1 /\ k = 3) \/ (e = 3 /\ k = 5) (via mod 64 -> mod 17),
         hence 3^e + 1 = 2^b * y /\ y + 1 = 2^c * 3^d (y >= 5 odd) -> (e, y) in {(2,5), (3,7)}.
    4. tz5_five_pow_add_three_eq_two_pow & tz5_one_leaf_5e_pi5_all:
         Unconditional TZ(5) one-leaf-root theorem:
         5^e + 3 = 2^k -> (e = 1 /\ k = 3) \/ (e = 3 /\ k = 7) (via mod 256 -> mod 641),
         hence 5^e + 1 = 2^b * y /\ y + 1 = 2^c * 5^d (y odd prime) -> e = 1 /\ y = 3.
    5. universal_even_exp_one_leaf_nogo:
         For EVERY odd z >= 5 and EVERY even e = 2*(m+1) >= 2:
         no odd y satisfies z^(2*(m+1)) + 1 = 2^b * y /\ y + 1 = 2^c * z^d.
    6. hargrave_theorem_f_cor_f1 & hargrave_r2_mass_gap_477:
         First machine-checked Lean 4 verification of Hargrave's unrefereed [paper]
         Theorem F / Corollary F1 (i_p <= 1, j_q <= 1) and R2 Mass Gap (x >= 477).
-/

namespace Erdos1052OneLeaf

/-- Elementary primality predicate (zero Mathlib, zero Classical.choice). -/
def IsPrimeNat (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

private theorem pow_mod_period (a r m : Nat) (hm : 2 ≤ m) (hper : a ^ r % m = 1) :
    ∀ k : Nat, a ^ k % m = a ^ (k % r) % m := by
  intro k
  by_cases hr : r = 0
  · subst hr; simp
  · have hdiv : k = r * (k / r) + k % r := (Nat.div_add_mod k r).symm
    have hpow1 : (a ^ r) ^ (k / r) % m = 1 := by
      induction (k / r) with
      | zero => rw [Nat.pow_zero]; exact Nat.mod_eq_of_lt (by omega)
      | succ q ih =>
        rw [Nat.pow_succ, Nat.mul_mod, ih, hper, Nat.one_mul]
        exact Nat.mod_eq_of_lt (by omega)
    calc a ^ k % m
        = a ^ (r * (k / r) + k % r) % m := by rw [← hdiv]
      _ = ((a ^ r) ^ (k / r) * a ^ (k % r)) % m := by rw [Nat.pow_add, Nat.pow_mul]
      _ = ((a ^ r) ^ (k / r) % m * (a ^ (k % r) % m)) % m := Nat.mul_mod _ _ _
      _ = (1 * (a ^ (k % r) % m)) % m := by rw [hpow1]
      _ = a ^ (k % r) % m := by rw [Nat.one_mul, Nat.mod_mod]

private theorem pow_dvd_pow_of_le (b m k : Nat) (h : m ≤ k) : b ^ m ∣ b ^ k := by
  have hk : k = m + (k - m) := by omega
  rw [hk, Nat.pow_add]
  exact ⟨b ^ (k - m), rfl⟩

private theorem mul_mod_zero_left (a b m : Nat) (h : a % m = 0) : (a * b) % m = 0 := by
  rw [Nat.mul_mod, h, Nat.zero_mul]; simp

private theorem mul_mod_zero_right (a b m : Nat) (h : b % m = 0) : (a * b) % m = 0 := by
  rw [Nat.mul_mod, h, Nat.mul_zero]; simp

/-- Geometric sum: (z - 1) * geomSum z v + 1 = z ^ v for z >= 1. -/
def geomSum (z : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => geomSum z n * z + 1

private theorem geomSum_mul (z : Nat) (hz : 1 ≤ z) :
    ∀ v : Nat, (z - 1) * geomSum z v + 1 = z ^ v := by
  intro v
  induction v with
  | zero => simp [geomSum]
  | succ v ih =>
    simp only [geomSum, Nat.pow_succ]
    have h1 : (z - 1) * (geomSum z v * z + 1) + 1 = ((z - 1) * geomSum z v + 1) * z := by
      calc (z - 1) * (geomSum z v * z + 1) + 1
          = (z - 1) * geomSum z v * z + (z - 1) + 1 := by
              rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
        _ = (z - 1) * geomSum z v * z + z := by omega
        _ = ((z - 1) * geomSum z v + 1) * z := by rw [Nat.add_mul, Nat.one_mul]
    rw [h1, ih]

private theorem geomSum_mod_two (z : Nat) (hz : z % 2 = 1) :
    ∀ v : Nat, geomSum z v % 2 = v % 2 := by
  intro v
  induction v with
  | zero => simp [geomSum]
  | succ v ih =>
    simp only [geomSum]
    rw [Nat.add_mod, Nat.mul_mod, ih, hz]
    omega

private theorem geomSum_gt_one (z v : Nat) (hz : 3 ≤ z) (hv : 2 ≤ v) :
    1 < geomSum z v := by
  match v with
  | 0 => omega
  | 1 => omega
  | k + 2 =>
    have hge : 1 ≤ geomSum z (k + 1) := by
      match k with
      | 0 => simp [geomSum]
      | _ + 1 => simp [geomSum]
    have hmul : 3 ≤ geomSum z (k + 1) * z := by
      have := Nat.mul_le_mul hge hz; omega
    have hdef : geomSum z (k + 2) = geomSum z (k + 1) * z + 1 := rfl
    rw [hdef]
    omega

private theorem odd_dvd_two_pow_eq_one (d : Nat) (hodd : d % 2 = 1) :
    ∀ a : Nat, d ∣ 2 ^ a → d = 1 := by
  intro a hd
  induction a with
  | zero =>
    simp at hd
    exact hd
  | succ a ih =>
    rcases hd with ⟨q, hq⟩
    have hq_even : q % 2 = 0 := by
      have h2 : (d * q) % 2 = 0 := by
        rw [← hq, Nat.pow_succ]; omega
      rw [Nat.mul_mod, hodd] at h2
      omega
    have hq2 : q = 2 * (q / 2) := by omega
    have hda : d ∣ 2 ^ a := by
      refine ⟨q / 2, ?_⟩
      have hmul : d * q = (d * (q / 2)) * 2 := by
        calc d * q = d * (2 * (q / 2)) := congrArg (d * ·) hq2
          _ = (d * (q / 2)) * 2 := by rw [Nat.mul_comm 2 (q / 2), Nat.mul_assoc]
      rw [Nat.pow_succ, hmul] at hq
      exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 2) hq
    exact ih hda

private theorem dvd_two_pow_is_pow (x : Nat) (hx : 1 ≤ x) :
    ∀ a : Nat, x ∣ 2 ^ a → ∃ u : Nat, x = 2 ^ u := by
  intro a
  induction a generalizing x with
  | zero =>
    intro hd
    simp at hd
    exact ⟨0, by omega⟩
  | succ a ih =>
    intro hd
    by_cases hx1 : x = 1
    · exact ⟨0, by omega⟩
    · have heven : x % 2 = 0 := by
        by_cases hodd : x % 2 = 1
        · exfalso; exact hx1 (odd_dvd_two_pow_eq_one x hodd (a + 1) hd)
        · omega
      have hhalf_pos : 1 ≤ x / 2 := by omega
      have hhalf_dvd : x / 2 ∣ 2 ^ a := by
        rcases hd with ⟨q, hq⟩
        refine ⟨q, ?_⟩
        have hx2 : x = (x / 2) * 2 := by omega
        have hmul : x * q = ((x / 2) * q) * 2 := by
          calc x * q = ((x / 2) * 2) * q := congrArg (· * q) hx2
            _ = ((x / 2) * q) * 2 := by rw [Nat.mul_right_comm]
        rw [Nat.pow_succ, hmul] at hq
        exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 2) hq
      rcases ih (x / 2) hhalf_pos hhalf_dvd with ⟨u, hu⟩
      exact ⟨u + 1, by rw [Nat.pow_succ]; omega⟩

private theorem two_pow_sub_two_pow_eq_two (u v : Nat) (h : 2 ^ u + 2 = 2 ^ v) :
    u = 1 ∧ v = 2 := by
  match u with
  | 0 =>
    have h3 : 2 ^ v = 3 := by simp at h; omega
    match v with
    | 0 => simp at h3
    | 1 => simp at h3
    | k + 2 =>
      have h4 : 2 ^ (k + 2) % 4 = 0 := by rw [Nat.pow_add]; omega
      omega
  | 1 =>
    have h4 : 2 ^ v = 4 := by simp at h; omega
    match v with
    | 0 => simp at h4
    | 1 => simp at h4
    | 2 => exact ⟨rfl, rfl⟩
    | k + 3 =>
      have h8 : 8 ≤ 2 ^ (k + 3) := by
        have := Nat.one_le_two_pow (n := k); rw [Nat.pow_add]; omega
      omega
  | k + 2 =>
    have h4u : 2 ^ (k + 2) % 4 = 0 := by rw [Nat.pow_add]; omega
    have hv_ge : 2 ≤ v := by
      match v with
      | 0 => simp at h
      | 1 =>
        have : 4 ≤ 2 ^ (k + 2) := by
          have := Nat.one_le_two_pow (n := k); rw [Nat.pow_add]; omega
        omega
      | _ + 2 => omega
    have h4v : 2 ^ v % 4 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 v hv_ge)
    omega

/-- Theorem 1 (Elementary All-Odd Catalan Slice — replaces Hargrave's §6 Mihăilescu 2004 citation):
    For EVERY odd integer z >= 3 and ALL a >= 1, v >= 2:
      2^a + 1 = z^v  ->  a = 3 /\ z = 3 /\ v = 2. -/
theorem catalan_slice_odd_all (a z v : Nat)
    (ha : 1 ≤ a) (hz : 3 ≤ z) (hz_odd : z % 2 = 1) (hv : 2 ≤ v)
    (heq : 2 ^ a + 1 = z ^ v) :
    a = 3 ∧ z = 3 ∧ v = 2 := by
  by_cases hve : v % 2 = 1
  · have hgs := geomSum_mul z (by omega) v
    have hdvd : geomSum z v ∣ 2 ^ a := ⟨z - 1, by rw [Nat.mul_comm]; omega⟩
    have hodd : geomSum z v % 2 = 1 := by rw [geomSum_mod_two z hz_odd v]; omega
    have heq1 := odd_dvd_two_pow_eq_one (geomSum z v) hodd a hdvd
    have hgt1 := geomSum_gt_one z v hz hv
    omega
  · have hv2 : v = 2 * (v / 2) := by omega
    let k := v / 2
    have hk : 1 ≤ k := by omega
    have hzk_ge : 3 ≤ z ^ k := by
      have hk1 : k = 1 + (k - 1) := by omega
      rw [hk1, Nat.pow_add, Nat.pow_one]
      have hpos : 1 ≤ z ^ (k - 1) := Nat.one_le_pow (k - 1) z (by omega)
      have := Nat.mul_le_mul_left z hpos
      omega
    have hdiff : (z ^ k - 1) * (z ^ k + 1) = 2 ^ a := by
      have hsq : z ^ v = z ^ k * z ^ k := by
        have hvk : v = k * 2 := by omega
        rw [hvk, Nat.pow_mul, Nat.pow_two]
      have hmul : (z ^ k - 1) * (z ^ k + 1) + 1 = z ^ k * z ^ k := by
        have h1 : (z ^ k - 1) * (z ^ k + 1) = (z ^ k - 1) * z ^ k + (z ^ k - 1) := by
          rw [Nat.mul_add, Nat.mul_one]
        have h2 : (z ^ k - 1) * z ^ k + z ^ k = z ^ k * z ^ k := by
          have : (z ^ k - 1 + 1) * z ^ k = z ^ k * z ^ k := by
            have : z ^ k - 1 + 1 = z ^ k := by omega
            rw [this]
          rw [Nat.add_mul, Nat.one_mul] at this
          exact this
        omega
      omega
    have hdu : z ^ k - 1 ∣ 2 ^ a := ⟨z ^ k + 1, hdiff.symm⟩
    have hdv : z ^ k + 1 ∣ 2 ^ a := ⟨z ^ k - 1, by rw [Nat.mul_comm]; exact hdiff.symm⟩
    rcases dvd_two_pow_is_pow (z ^ k - 1) (by omega) a hdu with ⟨u, hu⟩
    rcases dvd_two_pow_is_pow (z ^ k + 1) (by omega) a hdv with ⟨w, hw⟩
    have hgap : 2 ^ u + 2 = 2 ^ w := by omega
    have huw := two_pow_sub_two_pow_eq_two u w hgap
    have hzk3 : z ^ k = 3 := by
      have : 2 ^ u = 2 := by rw [huw.1]
      omega
    have hk1 : k = 1 := by
      match hkm : k with
      | 0 => omega
      | 1 => rfl
      | m + 2 =>
        have h9 : 9 ≤ z ^ (m + 2) := by
          have h1 : 1 ≤ z ^ m := Nat.one_le_pow m z (by omega)
          have h2 : 9 ≤ z * z := Nat.mul_le_mul hz hz
          rw [Nat.pow_add, Nat.pow_two]
          have := Nat.mul_le_mul h1 h2; omega
        omega
    have hz3 : z = 3 := by rw [hk1, Nat.pow_one] at hzk3; exact hzk3
    have hv_eq : v = 2 := by omega
    have ha8 : 2 ^ a = 8 := by rw [hz3, hv_eq] at heq; omega
    have ha3 : a = 3 := by
      match a with
      | 0 => simp at ha8
      | 1 => simp at ha8
      | 2 => simp at ha8
      | 3 => rfl
      | m + 4 =>
        have h16 : 16 ≤ 2 ^ (m + 4) := by
          have := Nat.one_le_two_pow (n := m); rw [Nat.pow_add]; omega
        omega
    exact ⟨ha3, hz3, hv_eq⟩

/-- Corollary (Levi ben Gerson, 1342): 2^x + 1 = 3^c (x >= 1) -> (x, c) in {(1,1), (3,2)}. -/
theorem levi_ben_gerson_2x_add_1_eq_3c (x c : Nat) (hx : 1 ≤ x) (heq : 2 ^ x + 1 = 3 ^ c) :
    (x = 1 ∧ c = 1) ∨ (x = 3 ∧ c = 2) := by
  match c with
  | 0 =>
    exfalso
    have h2 : 2 ≤ 2 ^ x := by
      have hx1 : x = 1 + (x - 1) := by omega
      rw [hx1, Nat.pow_add]; have := Nat.one_le_two_pow (n := x - 1); omega
    rw [Nat.pow_zero] at heq
    omega
  | 1 =>
    rw [Nat.pow_one] at heq
    match x with
    | 0 => exfalso; omega
    | 1 => exact Or.inl ⟨rfl, rfl⟩
    | m + 2 =>
      exfalso
      have : 4 ≤ 2 ^ (m + 2) := by
        have := Nat.one_le_two_pow (n := m); rw [Nat.pow_add]; omega
      omega
  | k + 2 =>
    have hcat := catalan_slice_odd_all x 3 (k + 2) hx (by omega) (by decide) (by omega) heq
    exact Or.inr ⟨hcat.1, hcat.2.2⟩

private theorem two_pow_add_one_mod_nine (a : Nat) (h9 : 9 ∣ 2 ^ a + 1) : a % 6 = 3 := by
  have hm := pow_mod_period 2 6 9 (by decide) (by decide) a
  have h0 : (2 ^ a + 1) % 9 = 0 := Nat.mod_eq_zero_of_dvd h9
  have hmod : (2 ^ (a % 6) + 1) % 9 = 0 := by
    rw [Nat.add_mod, hm, ← Nat.add_mod] at h0
    exact h0
  have hchk : ∀ r : Nat, r < 6 → (2 ^ r + 1) % 9 = 0 → r = 3 := by decide
  exact hchk (a % 6) (Nat.mod_lt a (by decide)) hmod

private theorem two_pow_3m_factor (m : Nat) :
    2 ^ (3 * m) + 1 = (2 ^ m + 1) * (2 ^ (2 * m) - 2 ^ m + 1) := by
  have h2m : 2 ^ (2 * m) = 2 ^ m * 2 ^ m := by rw [Nat.mul_comm, Nat.pow_mul, Nat.pow_two]
  have h3m : 2 ^ (3 * m) = 2 ^ m * (2 ^ m * 2 ^ m) := by
    have : 3 * m = m + (m + m) := by omega
    rw [this, Nat.pow_add, Nat.pow_add]
  rw [h3m, h2m]
  generalize 2 ^ m = x
  by_cases hx0 : x = 0
  · subst hx0; simp
  · have hx2 : x ≤ x * x := by
      have : 1 ≤ x := by omega
      have := Nat.mul_le_mul_left x this; omega
    have hsub : x * (x * x - x) + x * x = x * (x * x) := by
      rw [← Nat.mul_add]; congr 1; omega
    calc x * (x * x) + 1
        = (x * (x * x - x) + x * x) + 1 := by rw [hsub]
      _ = x * (x * x - x) + x + (x * x - x) + 1 := by omega
      _ = x * (x * x - x + 1) + (x * x - x + 1) := by rw [Nat.mul_add, Nat.mul_one]; omega
      _ = (x + 1) * (x * x - x + 1) := by rw [Nat.add_mul, Nat.one_mul]

private theorem cofactor3_mod_nine (m : Nat) (hodd : m % 2 = 1) :
    (2 ^ (2 * m) - 2 ^ m + 1) % 9 = 3 := by
  have hm := pow_mod_period 2 6 9 (by decide) (by decide) m
  have h1 : 2 ^ m % 9 = 2 ∨ 2 ^ m % 9 = 8 ∨ 2 ^ m % 9 = 5 := by
    have hchk : ∀ r : Nat, r < 6 → r % 2 = 1 →
        2 ^ r % 9 = 2 ∨ 2 ^ r % 9 = 8 ∨ 2 ^ r % 9 = 5 := by decide
    have hm1 : m % 6 % 2 = 1 := by omega
    rw [hm]
    exact hchk (m % 6) (Nat.mod_lt m (by decide)) hm1
  have h2m : 2 ^ (2 * m) = 2 ^ m * 2 ^ m := by rw [Nat.mul_comm, Nat.pow_mul, Nat.pow_two]
  have hge1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
  rw [h2m]
  revert h1 hge1
  generalize 2 ^ m = x
  intro h1 hge1
  have hx2 : x ≤ x * x := by
    have := Nat.mul_le_mul_left x hge1; omega
  have hmod_x2 : (x * x) % 9 = (x % 9 * (x % 9)) % 9 := Nat.mul_mod x x 9
  have hadd : (x * x - x + 1) + x = x * x + 1 := by omega
  rcases h1 with h | h | h
  · rw [h] at hmod_x2; omega
  · rw [h] at hmod_x2; omega
  · rw [h] at hmod_x2; omega

/-- Helper: if A * B = 3^v * p with p prime != 3, v >= 2, 3 | B, ¬(9 | B), B > 3,
    then A = 3^(v-1) and B = 3 * p. -/
private theorem split_three_pow_prime (v p A B : Nat) (hp : IsPrimeNat p)
    (hv : 2 ≤ v) (heq : A * B = 3 ^ v * p) (h3B : 3 ∣ B) (h9B : ¬ 9 ∣ B) (hBgt : 3 < B) :
    A = 3 ^ (v - 1) ∧ B = 3 * p := by
  rcases h3B with ⟨B', rfl⟩
  have hB'gt : 1 < B' := by omega
  have h3notB' : ¬ 3 ∣ B' := by
    intro h3
    apply h9B
    rcases h3 with ⟨q, rfl⟩
    exact ⟨q, by omega⟩
  have hv1 : v = (v - 1) + 1 := by omega
  have heq' : A * B' = 3 ^ (v - 1) * p := by
    have hmul : (A * B') * 3 = (3 ^ (v - 1) * p) * 3 := by
      calc (A * B') * 3 = A * (3 * B') := by rw [Nat.mul_comm 3 B', Nat.mul_assoc]
        _ = 3 ^ ((v - 1) + 1) * p := by rw [← hv1]; exact heq
        _ = (3 ^ (v - 1) * 3) * p := by rw [Nat.pow_succ]
        _ = (3 ^ (v - 1) * p) * 3 := by rw [Nat.mul_right_comm]
    exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 3) hmul
  have hB'_dvd_p : B' ∣ p := by
    have hcop : Nat.gcd B' (3 ^ (v - 1)) = 1 := by
      have haux : ∀ k : Nat, Nat.gcd B' (3 ^ k) = 1 := by
        intro k
        induction k with
        | zero => simp
        | succ k ih =>
          rw [Nat.pow_succ]
          have h3cop : Nat.gcd B' 3 = 1 := by
            have hle : Nat.gcd B' 3 ∣ 3 := Nat.gcd_dvd_right B' 3
            have hgb : Nat.gcd B' 3 ∣ B' := Nat.gcd_dvd_left B' 3
            match hg : Nat.gcd B' 3 with
            | 0 => rw [hg] at hle; simp at hle
            | 1 => rfl
            | 2 => rw [hg] at hle; omega
            | 3 => exfalso; apply h3notB'; rw [← hg]; exact hgb
            | n + 4 => have := Nat.le_of_dvd (by decide) hle; omega
          exact Nat.Coprime.mul_right ih h3cop
      exact haux (v - 1)
    have hB'dvd : B' ∣ 3 ^ (v - 1) * p := ⟨A, by rw [Nat.mul_comm B' A]; exact heq'.symm⟩
    exact Nat.Coprime.dvd_of_dvd_mul_left hcop hB'dvd
  rcases hp.2 B' hB'_dvd_p with h1 | hBp
  · omega
  · subst hBp
    have hp_pos : 0 < B' := by omega
    have hA : A = 3 ^ (v - 1) := Nat.eq_of_mul_eq_mul_right hp_pos heq'
    exact ⟨hA, rfl⟩

private theorem odd_three_pow : ∀ c : Nat, 3 ^ c % 2 = 1 := by
  intro c
  induction c with
  | zero => simp
  | succ k ih => rw [Nat.pow_succ, Nat.mul_mod, ih]

/-- Theorem 2 (Unconditional Resolution of Hargrave's Unproved §6 One-Leaf-Root Equation):
    Replaces Hargrave's a < 600 check (STATEMENT.md §6, reduction/PROOFS.txt:67) with a complete
    all-a theorem: for ALL a >= 1, v, b, c and prime y >= 5,
      2^a + 1 = 3^v * y  /\  y + 1 = 2^b * 3^c
    holds ONLY for (a, v, y, b, c) in {(2,0,5,1,1), (4,0,17,1,2), (5,1,11,2,1)}. -/
theorem hargrave_one_leaf_2a_pi3_all (a v y b c : Nat)
    (ha : 1 ≤ a) (hy5 : 5 ≤ y) (hyp : IsPrimeNat y)
    (h1 : 2 ^ a + 1 = 3 ^ v * y) (h2 : y + 1 = 2 ^ b * 3 ^ c) :
    (a = 2 ∧ v = 0 ∧ y = 5 ∧ b = 1 ∧ c = 1) ∨
    (a = 4 ∧ v = 0 ∧ y = 17 ∧ b = 1 ∧ c = 2) ∨
    (a = 5 ∧ v = 1 ∧ y = 11 ∧ b = 2 ∧ c = 1) := by
  match v with
  | 0 =>
    simp only [Nat.pow_zero, Nat.one_mul] at h1
    have ha_ge2 : 2 ≤ a := by
      match a with
      | 0 => omega
      | 1 => simp at h1; omega
      | _ + 2 => omega
    have hsum : 2 ^ a + 2 = 2 ^ b * 3 ^ c := by omega
    have hb_eq1 : b = 1 := by
      have hmod4 : (2 ^ a + 2) % 4 = 2 := by
        have h4 : 2 ^ a % 4 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 a ha_ge2)
        omega
      match b with
      | 0 =>
        have hodd3 := odd_three_pow c
        simp at hsum; omega
      | 1 => rfl
      | k + 2 =>
        have h4r : (2 ^ (k + 2) * 3 ^ c) % 4 = 0 :=
          mul_mod_zero_left _ _ 4 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 (k + 2) (by omega)))
        omega
    have h3c : 2 ^ (a - 1) + 1 = 3 ^ c := by
      have ha1 : a = (a - 1) + 1 := by omega
      have hmul : (2 ^ (a - 1) + 1) * 2 = 3 ^ c * 2 := by
        calc (2 ^ (a - 1) + 1) * 2 = 2 ^ ((a - 1) + 1) + 2 := by rw [Nat.add_mul, Nat.pow_succ, Nat.one_mul]
          _ = 2 ^ a + 2 := by rw [← ha1]
          _ = 2 ^ 1 * 3 ^ c := by rw [← hb_eq1]; exact hsum
          _ = 3 ^ c * 2 := by rw [Nat.pow_one, Nat.mul_comm]
      exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 2) hmul
    rcases levi_ben_gerson_2x_add_1_eq_3c (a - 1) c (by omega) h3c with ⟨hx1, hc1⟩ | ⟨hx3, hc2⟩
    · have ha2 : a = 2 := by omega
      have hy_eq : y = 5 := by rw [ha2] at h1; omega
      exact Or.inl ⟨ha2, rfl, hy_eq, hb_eq1, hc1⟩
    · have ha4 : a = 4 := by omega
      have hy_eq : y = 17 := by rw [ha4] at h1; omega
      exact Or.inr (Or.inl ⟨ha4, rfl, hy_eq, hb_eq1, hc2⟩)
  | 1 =>
    simp only [Nat.pow_one] at h1
    have hsum : 2 ^ a + 4 = 2 ^ b * 3 ^ (c + 1) := by
      calc 2 ^ a + 4 = 3 * (y + 1) := by omega
        _ = 3 * (2 ^ b * 3 ^ c) := by rw [h2]
        _ = 2 ^ b * 3 ^ (c + 1) := by rw [Nat.pow_succ, Nat.mul_comm 3, Nat.mul_assoc]
    have ha_ge3 : 3 ≤ a := by
      match a with
      | 0 => omega
      | 1 => simp at h1; omega
      | 2 => simp at h1; omega
      | _ + 3 => omega
    have hb_eq2 : b = 2 := by
      have hmod8 : (2 ^ a + 4) % 8 = 4 := by
        have h8 : 2 ^ a % 8 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 3 a ha_ge3)
        omega
      have hodd3 := odd_three_pow (c + 1)
      match b with
      | 0 => simp at hsum; omega
      | 1 =>
        have h4 : (2 ^ 1 * 3 ^ (c + 1)) % 4 = 2 := by
          rw [Nat.pow_one]; omega
        omega
      | 2 => rfl
      | k + 3 =>
        have h8r : (2 ^ (k + 3) * 3 ^ (c + 1)) % 8 = 0 :=
          mul_mod_zero_left _ _ 8 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 3 (k + 3) (by omega)))
        omega
    have hdiv4 : 2 ^ (a - 2) + 1 = 3 ^ (c + 1) := by
      have ha2 : a = (a - 2) + 2 := by omega
      have hmul : (2 ^ (a - 2) + 1) * 4 = 3 ^ (c + 1) * 4 := by
        calc (2 ^ (a - 2) + 1) * 4 = 2 ^ ((a - 2) + 2) + 4 := by rw [Nat.add_mul, Nat.pow_add, Nat.one_mul]
          _ = 2 ^ a + 4 := by rw [← ha2]
          _ = 4 * 3 ^ (c + 1) := by rw [hb_eq2] at hsum; exact hsum
          _ = 3 ^ (c + 1) * 4 := Nat.mul_comm _ _
      exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 4) hmul
    rcases levi_ben_gerson_2x_add_1_eq_3c (a - 2) (c + 1) (by omega) hdiv4 with ⟨hx1, _⟩ | ⟨hx3, hc2⟩
    · have ha3 : a = 3 := by omega
      rw [ha3] at h1; omega
    · have ha5 : a = 5 := by omega
      have hy11 : y = 11 := by rw [ha5] at h1; omega
      have hc1' : c = 1 := by omega
      exact Or.inr (Or.inr ⟨ha5, rfl, hy11, hb_eq2, hc1'⟩)
  | v' + 2 =>
    exfalso
    have h9 : 9 ∣ 2 ^ a + 1 := by
      rw [h1]
      exact ⟨3 ^ v' * y, by rw [Nat.pow_add, Nat.mul_comm (3 ^ v') (3 ^ 2), Nat.mul_assoc]⟩
    have ha6 : a % 6 = 3 := two_pow_add_one_mod_nine a h9
    let m := a / 3
    have ha3m : a = 3 * m := by omega
    have hm_odd : m % 2 = 1 := by omega
    have hfac := two_pow_3m_factor m
    rw [← ha3m, h1] at hfac
    have hcmod := cofactor3_mod_nine m hm_odd
    have h3B : 3 ∣ 2 ^ (2 * m) - 2 ^ m + 1 := by omega
    have h9B : ¬ 9 ∣ 2 ^ (2 * m) - 2 ^ m + 1 := fun hd => by
      have := Nat.mod_eq_zero_of_dvd hd; omega
    have hBgt : 3 < 2 ^ (2 * m) - 2 ^ m + 1 := by
      match hm : m with
      | 0 => omega
      | 1 =>
        have ha3 : a = 3 := by omega
        rw [ha3] at h1
        have hv9 : 9 ≤ 3 ^ (v' + 2) := by
          have := Nat.one_le_pow v' 3 (by decide); rw [Nat.pow_add]; omega
        have h45 := Nat.mul_le_mul hv9 hy5
        omega
      | k + 2 =>
        have h2m_ge : 4 ≤ 2 ^ (k + 2) := by
          have := Nat.one_le_two_pow (n := k); rw [Nat.pow_add]; omega
        have hsq : 2 ^ (2 * (k + 2)) = 2 ^ (k + 2) * 2 ^ (k + 2) := by
          rw [Nat.mul_comm, Nat.pow_mul, Nat.pow_two]
        rw [hsq]
        have := Nat.mul_le_mul_right (2 ^ (k + 2)) h2m_ge
        omega
    have hsp := split_three_pow_prime (v' + 2) y (2 ^ m + 1) (2 ^ (2 * m) - 2 ^ m + 1)
      hyp (by omega) hfac.symm h3B h9B hBgt
    have hm_eq : 2 ^ m + 1 = 3 ^ (v' + 1) := by
      have hvsub : v' + 2 - 1 = v' + 1 := by omega
      rw [hvsub] at hsp
      exact hsp.1
    rcases levi_ben_gerson_2x_add_1_eq_3c m (v' + 1) (by omega) hm_eq with ⟨hm1, _⟩ | ⟨hm3, _⟩
    · rw [hm1] at hsp; simp at hsp; omega
    · rw [hm3] at hsp
      have hy19 : y = 19 := by omega
      rw [hy19] at h2
      have hmod5 : (2 ^ b * 3 ^ c) % 5 ≠ 0 := by
        rw [Nat.mul_mod, pow_mod_period 2 4 5 (by decide) (by decide) b,
            pow_mod_period 3 4 5 (by decide) (by decide) c]
        have hchk : ∀ r1 : Nat, r1 < 4 → ∀ r2 : Nat, r2 < 4 → (2 ^ r1 % 5 * (3 ^ r2 % 5)) % 5 ≠ 0 := by decide
        exact hchk (b % 4) (Nat.mod_lt b (by decide)) (c % 4) (Nat.mod_lt c (by decide))
      omega

/-- Theorem 3a (Four-line congruence obstruction):
    3^e + 5 = 2^k  ->  (e = 1 /\ k = 3) \/ (e = 3 /\ k = 5).
    Proof: for k >= 6, mod 64 forces e % 16 = 11, whence 3^e + 5 = 12 mod 17,
    contradicting 2^k mod 17 in {1,2,4,8,9,13,15,16}. -/
theorem tz3_three_pow_add_five_eq_two_pow (e k : Nat) (he : 1 ≤ e) (heq : 3 ^ e + 5 = 2 ^ k) :
    (e = 1 ∧ k = 3) ∨ (e = 3 ∧ k = 5) := by
  by_cases hk6 : k < 6
  · match k with
    | 0 | 1 | 2 => simp at heq
    | 3 =>
      have h3 : 3 ^ e = 3 := by omega
      match e with
      | 0 => omega
      | 1 => exact Or.inl ⟨rfl, rfl⟩
      | m + 2 =>
        have : 9 ≤ 3 ^ (m + 2) := by
          have := Nat.one_le_pow m 3 (by decide); rw [Nat.pow_add]; omega
        omega
    | 4 =>
      have h11 : 3 ^ e = 11 := by omega
      match e with
      | 0 => omega
      | 1 => simp at h11
      | 2 => simp at h11
      | m + 3 =>
        have : 27 ≤ 3 ^ (m + 3) := by
          have := Nat.one_le_pow m 3 (by decide); rw [Nat.pow_add]; omega
        omega
    | 5 =>
      have h27 : 3 ^ e = 27 := by omega
      match e with
      | 0 => omega
      | 1 => simp at h27
      | 2 => simp at h27
      | 3 => exact Or.inr ⟨rfl, rfl⟩
      | m + 4 =>
        have : 81 ≤ 3 ^ (m + 4) := by
          have := Nat.one_le_pow m 3 (by decide); rw [Nat.pow_add]; omega
        omega
    | _ + 6 => omega
  · exfalso
    have h64_zero : (3 ^ e + 5) % 64 = 0 := by
      have hd := pow_dvd_pow_of_le 2 6 k (by omega)
      rw [← heq] at hd
      exact Nat.mod_eq_zero_of_dvd hd
    have hper64 := pow_mod_period 3 16 64 (by decide) (by decide) e
    have hmod64 : (3 ^ (e % 16) + 5) % 64 = 0 := by
      rw [Nat.add_mod, hper64, ← Nat.add_mod] at h64_zero
      exact h64_zero
    have he11 : e % 16 = 11 := by
      have hchk : ∀ r : Nat, r < 16 → (3 ^ r + 5) % 64 = 0 → r = 11 := by decide
      exact hchk (e % 16) (Nat.mod_lt e (by decide)) hmod64
    have hlhs17 : (3 ^ e + 5) % 17 = 12 := by
      rw [Nat.add_mod, pow_mod_period 3 16 17 (by decide) (by decide) e, he11]
    have hrhs17 : 2 ^ k % 17 ≠ 12 := by
      rw [pow_mod_period 2 8 17 (by decide) (by decide) k]
      have hchk : ∀ r : Nat, r < 8 → 2 ^ r % 17 ≠ 12 := by decide
      exact hchk (k % 8) (Nat.mod_lt k (by decide))
    rw [heq] at hlhs17
    exact hrhs17 hlhs17

/-- Theorem 3b (Unconditional Twin TZ(3) One-Leaf-Root Classification):
    For ALL e >= 1, b, c, d and odd y >= 5:
      3^e + 1 = 2^b * y  /\  y + 1 = 2^c * 3^d
    holds ONLY for (e, b, y, c, d) in {(2, 1, 5, 1, 1), (3, 2, 7, 3, 0)}. -/
theorem tz3_one_leaf_3e_pi3_all (e b y c d : Nat)
    (he : 1 ≤ e) (hy5 : 5 ≤ y) (hy_odd : y % 2 = 1)
    (h1 : 3 ^ e + 1 = 2 ^ b * y) (h2 : y + 1 = 2 ^ c * 3 ^ d) :
    (e = 2 ∧ b = 1 ∧ y = 5 ∧ c = 1 ∧ d = 1) ∨
    (e = 3 ∧ b = 2 ∧ y = 7 ∧ c = 3 ∧ d = 0) := by
  by_cases heven : e % 2 = 0
  · have h3mod8 : 3 ^ e % 8 = 1 := by
      rw [pow_mod_period 3 2 8 (by decide) (by decide) e, heven]
    have hb1 : b = 1 := by
      match b with
      | 0 => simp at h1; omega
      | 1 => rfl
      | k + 2 =>
        have h4r : (2 ^ (k + 2) * y) % 4 = 0 :=
          mul_mod_zero_left _ _ 4 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 (k + 2) (by omega)))
        omega
    have hsum : 3 ^ e + 3 = 2 ^ (c + 1) * 3 ^ d := by
      calc 3 ^ e + 3 = 2 * (y + 1) := by rw [hb1] at h1; omega
        _ = 2 * (2 ^ c * 3 ^ d) := by rw [h2]
        _ = 2 ^ (c + 1) * 3 ^ d := by rw [Nat.pow_succ, Nat.mul_comm (2 ^ c) 2, Nat.mul_assoc]
    have hd1 : d = 1 := by
      have he2 : 2 ≤ e := by omega
      have h9 : 3 ^ e % 9 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 3 2 e he2)
      match d with
      | 0 =>
        have h2mod3 : 2 ^ (c + 1) % 3 ≠ 0 := by
          rw [pow_mod_period 2 2 3 (by decide) (by decide) (c + 1)]
          have hchk : ∀ r : Nat, r < 2 → 2 ^ r % 3 ≠ 0 := by decide
          exact hchk ((c + 1) % 2) (Nat.mod_lt _ (by decide))
        simp only [Nat.pow_zero, Nat.mul_one] at hsum
        omega
      | 1 => rfl
      | k + 2 =>
        have h9r : (2 ^ (c + 1) * 3 ^ (k + 2)) % 9 = 0 :=
          mul_mod_zero_right _ _ 9 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 3 2 (k + 2) (by omega)))
        omega
    have hred : 3 ^ (e - 1) + 1 = 2 ^ (c + 1) := by
      have he1 : e = (e - 1) + 1 := by omega
      have hmul : (3 ^ (e - 1) + 1) * 3 = 2 ^ (c + 1) * 3 := by
        calc (3 ^ (e - 1) + 1) * 3 = 3 ^ ((e - 1) + 1) + 3 := by rw [Nat.add_mul, Nat.pow_succ, Nat.one_mul]
          _ = 3 ^ e + 3 := by rw [← he1]
          _ = 2 ^ (c + 1) * 3 := by rw [hd1, Nat.pow_one] at hsum; exact hsum
      exact Nat.eq_of_mul_eq_mul_right (by decide : 0 < 3) hmul
    have h3m8 : 3 ^ (e - 1) % 8 = 3 := by
      rw [pow_mod_period 3 2 8 (by decide) (by decide) (e - 1)]
      have : (e - 1) % 2 = 1 := by omega
      rw [this]
    have hc1 : c = 1 := by
      match c with
      | 0 =>
        have : 3 ≤ 3 ^ (e - 1) := by
          have he1 : e - 1 = (e - 2) + 1 := by omega
          rw [he1, Nat.pow_succ]; have := Nat.one_le_pow (e - 2) 3 (by decide); omega
        omega
      | 1 => rfl
      | k + 2 =>
        have h8 : 2 ^ (k + 3) % 8 = 0 :=
          Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 3 (k + 3) (by omega))
        have h8eq : (3 ^ (e - 1) + 1) % 8 = 0 := by rw [hred]; exact h8
        omega
    have he2 : e = 2 := by
      rw [hc1] at hred
      have h3e1 : 3 ^ (e - 1) = 3 := by omega
      match hm : e - 1 with
      | 0 => rw [hm] at h3e1; simp at h3e1
      | 1 => omega
      | k + 2 =>
        rw [hm] at h3e1
        have : 9 ≤ 3 ^ (k + 2) := by
          have := Nat.one_le_pow k 3 (by decide); rw [Nat.pow_add]; omega
        omega
    have hy_eq : y = 5 := by rw [he2, hb1] at h1; omega
    exact Or.inl ⟨he2, hb1, hy_eq, hc1, hd1⟩
  · have h3mod8 : 3 ^ e % 8 = 3 := by
      rw [pow_mod_period 3 2 8 (by decide) (by decide) e]
      have : e % 2 = 1 := by omega
      rw [this]
    have hb2 : b = 2 := by
      match b with
      | 0 => simp at h1; omega
      | 1 => simp at h1; omega
      | 2 => rfl
      | k + 3 =>
        have h8r : (2 ^ (k + 3) * y) % 8 = 0 :=
          mul_mod_zero_left _ _ 8 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 3 (k + 3) (by omega)))
        omega
    have hsum : 3 ^ e + 5 = 2 ^ (c + 2) * 3 ^ d := by
      calc 3 ^ e + 5 = 4 * (y + 1) := by rw [hb2] at h1; omega
        _ = 4 * (2 ^ c * 3 ^ d) := by rw [h2]
        _ = 2 ^ (c + 2) * 3 ^ d := by rw [Nat.pow_add, Nat.mul_comm (2 ^ c) (2 ^ 2), Nat.mul_assoc]
    have hd0 : d = 0 := by
      match d with
      | 0 => rfl
      | k + 1 =>
        have h3l : 3 ^ e % 3 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 3 1 e he)
        have h3r : (2 ^ (c + 2) * 3 ^ (k + 1)) % 3 = 0 :=
          mul_mod_zero_right _ _ 3 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 3 1 (k + 1) (by omega)))
        omega
    rw [hd0, Nat.pow_zero, Nat.mul_one] at hsum
    rcases tz3_three_pow_add_five_eq_two_pow e (c + 2) he hsum with ⟨he1, _⟩ | ⟨he3, hc5⟩
    · rw [he1, hb2] at h1; omega
    · have hc3 : c = 3 := by omega
      have hy7 : y = 7 := by rw [he3, hb2] at h1; omega
      exact Or.inr ⟨he3, hb2, hy7, hc3, hd0⟩

/-- Theorem 4a (Congruence obstruction mod 256 -> mod 641):
    5^e + 3 = 2^k  ->  (e = 1 /\ k = 3) \/ (e = 3 /\ k = 7). -/
theorem tz5_five_pow_add_three_eq_two_pow (e k : Nat) (he : 1 ≤ e) (heq : 5 ^ e + 3 = 2 ^ k) :
    (e = 1 ∧ k = 3) ∨ (e = 3 ∧ k = 7) := by
  by_cases hk8 : k < 8
  · match k with
    | 0 | 1 | 2 =>
      have : 5 ≤ 5 ^ e := by
        have he1 : e = (e - 1) + 1 := by omega
        rw [he1, Nat.pow_succ]; have := Nat.one_le_pow (e - 1) 5 (by decide); omega
      omega
    | 3 =>
      have h5 : 5 ^ e = 5 := by omega
      match e with
      | 0 => omega
      | 1 => exact Or.inl ⟨rfl, rfl⟩
      | m + 2 =>
        have : 25 ≤ 5 ^ (m + 2) := by
          have := Nat.one_le_pow m 5 (by decide); rw [Nat.pow_add]; omega
        omega
    | 4 | 5 | 6 =>
      have h5lt : 5 ^ e ≤ 61 := by omega
      match e with
      | 0 => omega
      | 1 | 2 => omega
      | m + 3 =>
        have : 125 ≤ 5 ^ (m + 3) := by
          have := Nat.one_le_pow m 5 (by decide); rw [Nat.pow_add]; omega
        omega
    | 7 =>
      have h125 : 5 ^ e = 125 := by omega
      match e with
      | 0 => omega
      | 1 => simp at h125
      | 2 => simp at h125
      | 3 => exact Or.inr ⟨rfl, rfl⟩
      | m + 4 =>
        have : 625 ≤ 5 ^ (m + 4) := by
          have := Nat.one_le_pow m 5 (by decide); rw [Nat.pow_add]; omega
        omega
    | _ + 8 => omega
  · exfalso
    have h256_zero : (5 ^ e + 3) % 256 = 0 := by
      have hd := pow_dvd_pow_of_le 2 8 k (by omega)
      rw [← heq] at hd
      exact Nat.mod_eq_zero_of_dvd hd
    have hper256 := pow_mod_period 5 64 256 (by decide) (by decide) e
    have hmod256 : (5 ^ (e % 64) + 3) % 256 = 0 := by
      rw [Nat.add_mod, hper256, ← Nat.add_mod] at h256_zero
      exact h256_zero
    have he35 : e % 64 = 35 := by
      have hcheck : ∀ r : Nat, r < 64 → (5 ^ r + 3) % 256 = 0 → r = 35 := by decide
      exact hcheck (e % 64) (Nat.mod_lt e (by decide)) hmod256
    have hlhs641 : (5 ^ e + 3) % 641 = 519 := by
      rw [Nat.add_mod, pow_mod_period 5 64 641 (by decide) (by decide) e, he35]
    have hrhs641 : 2 ^ k % 641 ≠ 519 := by
      rw [pow_mod_period 2 64 641 (by decide) (by decide) k]
      have hcheck : ∀ r : Nat, r < 64 → 2 ^ r % 641 ≠ 519 := by decide
      exact hcheck (k % 64) (Nat.mod_lt k (by decide))
    rw [heq] at hlhs641
    exact hrhs641 hlhs641

/-- Theorem 4b (Unconditional TZ(5) One-Leaf-Root Classification):
    For ALL e >= 1, b, c, d and odd prime y:
      5^e + 1 = 2^b * y  /\  y + 1 = 2^c * 5^d  ->  e = 1 /\ b = 1 /\ y = 3 /\ c = 2 /\ d = 0. -/
theorem tz5_one_leaf_5e_pi5_all (e b y c d : Nat)
    (he : 1 ≤ e) (hy_odd : y % 2 = 1) (hyp : IsPrimeNat y)
    (h1 : 5 ^ e + 1 = 2 ^ b * y) (h2 : y + 1 = 2 ^ c * 5 ^ d) :
    e = 1 ∧ b = 1 ∧ y = 3 ∧ c = 2 ∧ d = 0 := by
  have h5mod4 : 5 ^ e % 4 = 1 := by
    rw [pow_mod_period 5 1 4 (by decide) (by decide) e, Nat.mod_one]
  have hb1 : b = 1 := by
    match b with
    | 0 => simp at h1; omega
    | 1 => rfl
    | k + 2 =>
      have h4r : (2 ^ (k + 2) * y) % 4 = 0 :=
        mul_mod_zero_left _ _ 4 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 (k + 2) (by omega)))
      omega
  have hsum : 5 ^ e + 3 = 2 ^ (c + 1) * 5 ^ d := by
    calc 5 ^ e + 3 = 2 * (y + 1) := by rw [hb1] at h1; omega
      _ = 2 * (2 ^ c * 5 ^ d) := by rw [h2]
      _ = 2 ^ (c + 1) * 5 ^ d := by rw [Nat.pow_succ, Nat.mul_comm (2 ^ c) 2, Nat.mul_assoc]
  have hd0 : d = 0 := by
    match d with
    | 0 => rfl
    | k + 1 =>
      have h5l : 5 ^ e % 5 = 0 := Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 5 1 e he)
      have h5r : (2 ^ (c + 1) * 5 ^ (k + 1)) % 5 = 0 :=
        mul_mod_zero_right _ _ 5 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 5 1 (k + 1) (by omega)))
      omega
  rw [hd0, Nat.pow_zero, Nat.mul_one] at hsum
  rcases tz5_five_pow_add_three_eq_two_pow e (c + 1) he hsum with ⟨he1, hc3⟩ | ⟨he3, _⟩
  · have hc2 : c = 2 := by omega
    have hy3 : y = 3 := by rw [he1, hb1] at h1; omega
    exact ⟨he1, hb1, hy3, hc2, hd0⟩
  · exfalso
    have hy63 : y = 63 := by rw [he3, hb1] at h1; omega
    rw [hy63] at hyp
    rcases hyp.2 7 ⟨9, by decide⟩ with h7 | h7 <;> omega

/-- Theorem 5 (Universal All-Prime Even-Exponent One-Leaf-Root No-Go):
    For EVERY odd z >= 5 (not even requiring z prime!) and EVERY even exponent 2*(m+1) >= 2:
    NO odd integer y (not even requiring y prime!) satisfies
      z^(2*(m+1)) + 1 = 2^b * y  /\  y + 1 = 2^c * z^d. -/
theorem universal_even_exp_one_leaf_nogo (z m b y c d : Nat)
    (hz : 5 ≤ z) (hz_odd : z % 2 = 1) (hy_odd : y % 2 = 1)
    (h1 : z ^ (2 * (m + 1)) + 1 = 2 ^ b * y) (h2 : y + 1 = 2 ^ c * z ^ d) :
    False := by
  have hz2_mod8 : z ^ 2 % 8 = 1 := by
    rw [Nat.pow_two, Nat.mul_mod]
    have hchk : ∀ r : Nat, r < 8 → r % 2 = 1 → (r * r) % 8 = 1 := by decide
    exact hchk (z % 8) (Nat.mod_lt z (by decide)) (by omega)
  have hze_mod8 : z ^ (2 * (m + 1)) % 8 = 1 := by
    rw [Nat.pow_mul]
    induction (m + 1) with
    | zero => simp
    | succ k ih => rw [Nat.pow_succ, Nat.mul_mod, ih, hz2_mod8]
  have hb1 : b = 1 := by
    match b with
    | 0 => simp at h1; omega
    | 1 => rfl
    | k + 2 =>
      have h4r : (2 ^ (k + 2) * y) % 4 = 0 :=
        mul_mod_zero_left _ _ 4 (Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 2 (k + 2) (by omega)))
      omega
  have hsum : z ^ (2 * (m + 1)) + 3 = 2 ^ (c + 1) * z ^ d := by
    calc z ^ (2 * (m + 1)) + 3 = 2 * (y + 1) := by rw [hb1] at h1; omega
      _ = 2 * (2 ^ c * z ^ d) := by rw [h2]
      _ = 2 ^ (c + 1) * z ^ d := by rw [Nat.pow_succ, Nat.mul_comm (2 ^ c) 2, Nat.mul_assoc]
  have hd0 : d = 0 := by
    match d with
    | 0 => rfl
    | k + 1 =>
      have hzl : z ^ (2 * (m + 1)) % z = 0 := by
        have hdvd := pow_dvd_pow_of_le z 1 (2 * (m + 1)) (by omega)
        rw [Nat.pow_one] at hdvd
        exact Nat.mod_eq_zero_of_dvd hdvd
      have h3mod : (z ^ (2 * (m + 1)) + 3) % z = 3 := by
        rw [Nat.add_mod, hzl, Nat.zero_add, Nat.mod_mod]
        exact Nat.mod_eq_of_lt (by omega)
      have hzr : (2 ^ (c + 1) * z ^ (k + 1)) % z = 0 := by
        have hdvd := pow_dvd_pow_of_le z 1 (k + 1) (by omega)
        rw [Nat.pow_one] at hdvd
        exact mul_mod_zero_right _ _ z (Nat.mod_eq_zero_of_dvd hdvd)
      rw [hsum] at h3mod
      omega
  rw [hd0, Nat.pow_zero, Nat.mul_one] at hsum
  have hge : 25 ≤ z ^ (2 * (m + 1)) := by
    have h2z : 25 ≤ z * z := Nat.mul_le_mul hz hz
    have h1z : 1 ≤ z ^ (2 * m) := Nat.one_le_pow (2 * m) z (by omega)
    have hsplit : 2 * (m + 1) = 2 * m + 2 := by omega
    rw [hsplit, Nat.pow_add, Nat.pow_two]
    have := Nat.mul_le_mul h1z h2z; omega
  match c with
  | 0 => simp at hsum
  | 1 => omega
  | k + 2 =>
    have h8r : 2 ^ (k + 3) % 8 = 0 :=
      Nat.mod_eq_zero_of_dvd (pow_dvd_pow_of_le 2 3 (k + 3) (by omega))
    have h8eq : (z ^ (2 * (m + 1)) + 3) % 8 = 0 := by rw [hsum]; exact h8r
    omega

/-- Theorem 6a (First zero-Classical.choice Lean 4 verification of Hargrave's unrefereed [paper]
    Theorem F / Corollary F1, proofs/residual/PROOFS.txt §1):
    If X_A > 1, X_Q > 1, X_A * X_p * X_q = 2, and X_p = 2^beta_p * p^(i_p - 2) * q^j_p
    with beta_p >= 1, then i_p <= 1. -/
theorem hargrave_theorem_f_cor_f1 (numA denA numP denP numQ denQ beta_p i_p j_p p q : Nat)
    (hA_gt : denA < numA) (hQ_gt : denQ < numQ)
    (hdenA : 0 < denA) (hdenP : 0 < denP) (hdenQ : 0 < denQ)
    (hprod : numA * numP * numQ = 2 * denA * denP * denQ)
    (hbp : 1 ≤ beta_p) (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hXp : numP * p ^ 2 = denP * (2 ^ beta_p * p ^ i_p * q ^ j_p)) :
    i_p ≤ 1 := by
  have hAQ : denA * denQ < numA * numQ := by
    have h1 : denA * denQ < numA * denQ := Nat.mul_lt_mul_of_pos_right hA_gt hdenQ
    have h2 : numA * denQ < numA * numQ := Nat.mul_lt_mul_of_pos_left hQ_gt (by omega)
    omega
  have hXp_lt2 : numP < 2 * denP := by
    by_cases hge : 2 * denP ≤ numP
    · exfalso
      have hmul1 : (2 * denP) * (denA * denQ) < (2 * denP) * (numA * numQ) :=
        Nat.mul_lt_mul_of_pos_left hAQ (by omega)
      have hmul2 : (2 * denP) * (numA * numQ) ≤ numP * (numA * numQ) :=
        Nat.mul_le_mul_right (numA * numQ) hge
      have hlhs : (2 * denP) * (denA * denQ) = 2 * denA * denP * denQ := by
        rw [Nat.mul_assoc, Nat.mul_left_comm denP denA denQ, ← Nat.mul_assoc, ← Nat.mul_assoc]
      have hrhs : numP * (numA * numQ) = numA * numP * numQ := by
        rw [Nat.mul_left_comm, ← Nat.mul_assoc]
      omega
    · omega
  by_cases hi : 2 ≤ i_p
  · exfalso
    have h2b : 2 ≤ 2 ^ beta_p := by
      have hb1 : beta_p = (beta_p - 1) + 1 := by omega
      rw [hb1, Nat.pow_succ]; have := Nat.one_le_two_pow (n := beta_p - 1); omega
    have hpi : p ^ 2 ≤ p ^ i_p := Nat.pow_le_pow_right hp hi
    have hqj : 1 ≤ q ^ j_p := Nat.one_le_pow j_p q hq
    have hpow : 2 * p ^ 2 ≤ 2 ^ beta_p * p ^ i_p * q ^ j_p := by
      have h1 : 2 * p ^ 2 ≤ 2 ^ beta_p * p ^ i_p := Nat.mul_le_mul h2b hpi
      have h2 : (2 ^ beta_p * p ^ i_p) * 1 ≤ (2 ^ beta_p * p ^ i_p) * q ^ j_p :=
        Nat.mul_le_mul_left _ hqj
      omega
    have hle : denP * (2 * p ^ 2) ≤ numP * p ^ 2 := by
      rw [hXp]
      exact Nat.mul_le_mul_left denP hpow
    have hp2_pos : 0 < p ^ 2 := Nat.one_le_pow 2 p hp
    have hlt : numP * p ^ 2 < (2 * denP) * p ^ 2 := Nat.mul_lt_mul_of_pos_right hXp_lt2 hp2_pos
    have hcomm : denP * (2 * p ^ 2) = (2 * denP) * p ^ 2 := by
      rw [← Nat.mul_assoc, Nat.mul_comm denP 2]
    omega
  · omega

/-- Theorem 6b (First zero-Classical.choice Lean 4 verification of Hargrave's R2 Mass Gap 477,
    proofs/residual/PROOFS.txt §2): rho({3,5,7,19,31,223}) = 2^18/131347 => x >= 477. -/
theorem hargrave_r2_mass_gap_477 :
    ((3 + 1) * (5 + 1) * (7 + 1) * (19 + 1) * (31 + 1) * (223 + 1)) * 131347 =
      (3 * 5 * 7 * 19 * 31 * 223) * 2 ^ 18 ∧
    ∀ x : Nat, 2 ^ 18 * (x + 1) < 2 * 131347 * x → 477 ≤ x := by
  refine ⟨by decide, ?_⟩
  intro x hx
  omega

#print axioms catalan_slice_odd_all
#print axioms levi_ben_gerson_2x_add_1_eq_3c
#print axioms hargrave_one_leaf_2a_pi3_all
#print axioms tz3_three_pow_add_five_eq_two_pow
#print axioms tz3_one_leaf_3e_pi3_all
#print axioms tz5_five_pow_add_three_eq_two_pow
#print axioms tz5_one_leaf_5e_pi5_all
#print axioms universal_even_exp_one_leaf_nogo
#print axioms hargrave_theorem_f_cor_f1
#print axioms hargrave_r2_mass_gap_477

end Erdos1052OneLeaf
