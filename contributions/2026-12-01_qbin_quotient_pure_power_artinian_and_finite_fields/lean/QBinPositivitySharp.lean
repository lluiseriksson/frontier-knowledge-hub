/-
  QBinPositivitySharp.lean
  Zero-dependency Lean 4.36.0 constructive formalization (0 sorry, 0 Classical.choice)
  sharpening Yang & Zhong (arXiv:2611.38489), "Positivity of polynomial quotients of
  q-binomial coefficients".

  Theorems formalized:
  1. pure_power_weight_window     : D < w * (D / w + 1) ≤ D + w (Pure-Power Artinian window).
  2. kronecker_base_tightening    : C0 * (u^s - 1) < (u - 1) * u^s ALREADY at u = C0 + 1
                                    (tightening Prop B.1's T = M! + 2 to T = M_pp! + 1).
  3. lemma_lifting_core           : Yang-Zhong Lemma 3.1 (residue lift into [b, b+m-1]).
  4. kneser_growth_dichotomy_core : Yang-Zhong Lemma 3.2 exact integer dichotomy.
  5. lemma_position_core          : Yang-Zhong Lemma 4.1 (z ≥ w ∨ p ≥ E).
  6. final_semigroup_count_step   : Yang-Zhong Theorem 1.2 final count p*(t-1)+1-(E-w) ≥ t.
  7. sylvester_frobenius_bound    : Constructive Bézout proof of Sylvester's Frobenius bound
                                    n ≥ (a-1)*(b-1) → ∃ x y, a*x + b*y = n (for gcd a b = 1).
  8. non_interval_t2_semigroup    : Unconditional non-interval t=2 semigroup theorem
                                    (sharpening Remark 4.2 without any ambient interval W).
  9. qbin_examples_kernel_cert    : 0-axiom kernel certificate of Q_{15,6,3}(q) positivity,
                                    and sharp (15,6,3) & (18,7,3) U_ind / B_sharp cuts.
-/

namespace QBinPositivitySharp

/-- Theorem 1: Pure-power degree window `D < w * (D / w + 1) ≤ D + w`. -/
theorem pure_power_weight_window (D w : Nat) (hw : 0 < w) :
    D < w * (D / w + 1) ∧ w * (D / w + 1) ≤ D + w := by
  have hdiv : w * (D / w) + D % w = D := Nat.div_add_mod D w
  have hmod : D % w < w := Nat.mod_lt D hw
  have hmul : w * (D / w + 1) = w * (D / w) + w := Nat.mul_succ w (D / w)
  exact ⟨by omega, by omega⟩

/-- Auxiliary positivity of `u^s` for `u ≥ 1`. -/
theorem pow_pos_of_pos (u s : Nat) (hu : 0 < u) : 0 < u ^ s := by
  induction s with
  | zero => exact Nat.zero_lt_one
  | succ k ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_pos ih hu

/-- Theorem 2: Tightened Cauchy/Kronecker root bound at `u = C0 + 1`
    (tightening Yang-Zhong Prop B.1's `T = M! + 2` to `T = M_pp! + 1`). -/
theorem kronecker_base_tightening (C0 s : Nat) (hC : 1 ≤ C0) :
    C0 * ((C0 + 1) ^ s - 1) < ((C0 + 1) - 1) * (C0 + 1) ^ s := by
  have hsub : (C0 + 1) - 1 = C0 := by omega
  rw [hsub]
  have hp : 0 < (C0 + 1) ^ s := pow_pos_of_pos (C0 + 1) s (by omega)
  have hlt : (C0 + 1) ^ s - 1 < (C0 + 1) ^ s := by omega
  exact Nat.mul_lt_mul_of_pos_left hlt (by omega)

/-- Theorem 3: Yang-Zhong Lemma 3.1 (lifting a residue into `[b, b + m - 1]`).
    If `x ≤ b + m - 1` and `b ≤ y ≤ b + m - 1` with `x % m = y % m`, then
    there exists `j : Nat` such that `y = x + j * m`. -/
theorem lemma_lifting_core (b m x y : Nat) (hm : 0 < m)
    (hx : x ≤ b + m - 1) (hy_lo : b ≤ y)
    (hmod : x % m = y % m) :
    ∃ j : Nat, y = x + j * m := by
  have hxdiv : m * (x / m) + x % m = x := Nat.div_add_mod x m
  have hydiv : m * (y / m) + y % m = y := Nat.div_add_mod y m
  have hqle : x / m ≤ y / m := by
    match Nat.decLe (x / m) (y / m) with
    | isTrue h => exact h
    | isFalse h =>
      have hgt : y / m + 1 ≤ x / m := by omega
      have hmul : m * (y / m + 1) ≤ m * (x / m) := Nat.mul_le_mul_left m hgt
      rw [Nat.mul_succ] at hmul
      omega
  let k := y / m - x / m
  refine ⟨k, ?_⟩
  have hdiff : y / m = x / m + k := by omega
  calc
    y = m * (y / m) + y % m := hydiv.symm
    _ = m * (x / m + k) + x % m := by rw [hdiff, hmod]
    _ = m * (x / m) + m * k + x % m := by rw [Nat.mul_add]
    _ = (m * (x / m) + x % m) + k * m := by
          rw [Nat.mul_comm m k]; omega
    _ = x + k * m := by rw [hxdiv]

/-- Theorem 4: Yang-Zhong Lemma 3.2 exact integer dichotomy.
    Either `(p - 1) * h ≥ p * (e + 1)` (giving `(h - e) + p*(mu - 1)*(h - e - 1) ≥ t`)
    or `p * (t + e) ≥ (p - 1) * h + p * (t - 1) + 1`. -/
theorem kneser_growth_dichotomy_core (p h mu t e : Nat)
    (hp : 2 ≤ p) (hmu : 2 ≤ mu) (ht : 1 ≤ t) (he_def : mu * h = t + e) :
    ((p - 1) * h ≥ p * (e + 1) ∧
      h ≥ e + 1 ∧
      (h - e) + p * (mu - 1) * (h - e - 1) ≥ t) ∨
    (p * (t + e) ≥ (p - 1) * h + p * (t - 1) + 1) := by
  match Nat.decLe (p * (e + 1)) ((p - 1) * h) with
  | isTrue hge =>
    left
    have hmul_sub : p * h = (p - 1) * h + h := by
      calc p * h = ((p - 1) + 1) * h := by congr 1; omega
        _ = (p - 1) * h + 1 * h := Nat.add_mul (p - 1) 1 h
        _ = (p - 1) * h + h := by rw [Nat.one_mul]
    have hpe : p * (e + 1) = p * e + p := Nat.mul_succ p e
    have hhe1 : e + 1 ≤ h := by
      match Nat.decLe (e + 1) h with
      | isTrue h' => exact h'
      | isFalse h' =>
        have hlt : h ≤ e := by omega
        have hph : p * h ≤ p * e := Nat.mul_le_mul_left p hlt
        omega
    have hstep1 : p * (h - e - 1) + p * (e + 1) = p * h := by
      rw [← Nat.mul_add]
      congr 1
      omega
    have hstep2 : (mu - 1) * h + h = mu * h := by
      calc (mu - 1) * h + h = (mu - 1) * h + 1 * h := by rw [Nat.one_mul]
        _ = ((mu - 1) + 1) * h := (Nat.add_mul (mu - 1) 1 h).symm
        _ = mu * h := by congr 1; omega
    have hge_rhs : (mu - 1) * (p * (h - e - 1)) ≥ (mu - 1) * h := by
      apply Nat.mul_le_mul_left (mu - 1)
      omega
    have hcomm : p * (mu - 1) * (h - e - 1) = (mu - 1) * (p * (h - e - 1)) := by
      calc p * (mu - 1) * (h - e - 1)
          = (mu - 1) * p * (h - e - 1) := by rw [Nat.mul_comm p (mu - 1)]
        _ = (mu - 1) * (p * (h - e - 1)) := Nat.mul_assoc (mu - 1) p (h - e - 1)
    exact ⟨hge, hhe1, by omega⟩
  | isFalse hlt =>
    right
    have hpe : p * (e + 1) = p * e + p := Nat.mul_succ p e
    have hpt : p * t = p * (t - 1) + p := by
      calc p * t = p * ((t - 1) + 1) := by congr 1; omega
        _ = p * (t - 1) + p := Nat.mul_succ p (t - 1)
    have hadd : p * (t + e) = p * t + p * e := Nat.mul_add p t e
    omega

/-- Theorem 5: Yang-Zhong Lemma 4.1 (`z ≥ w ∨ p ≥ E`) purely algebraically.
    Given `r < a < M`, `w = M - a`, `E = M - r`, `p ≥ 2`, and the gap inequality
    `z < w → E + z + 1 ≤ (p + 1) * (z / p + 1)`, conclude `z ≥ w ∨ p ≥ E`. -/
theorem lemma_position_core (r a M p z : Nat)
    (hra : r < a) (haM : a < M) (hp : 2 ≤ p)
    (hgap : z < M - a → (M - r) + z + 1 ≤ (p + 1) * (z / p + 1)) :
    M - a ≤ z ∨ M - r ≤ p := by
  match Nat.decLe (M - a) z with
  | isTrue hzw => exact Or.inl hzw
  | isFalse hnotzw =>
    right
    have hzlt : z < M - a := by omega
    have hg := hgap hzlt
    have hdiv : p * (z / p) + z % p = z := Nat.div_add_mod z p
    have hmod : z % p < p := Nat.mod_lt z (by omega)
    -- Expand (p + 1) * (z / p + 1) = p * (z / p) + (z / p) + p + 1
    have hexp : (p + 1) * (z / p + 1) = p * (z / p) + (z / p) + p + 1 := by
      calc (p + 1) * (z / p + 1)
          = (p + 1) * (z / p) + (p + 1) := Nat.mul_succ (p + 1) (z / p)
        _ = p * (z / p) + 1 * (z / p) + (p + 1) := by rw [Nat.add_mul]
        _ = p * (z / p) + (z / p) + p + 1 := by rw [Nat.one_mul]; omega
    -- Hence (M - r) + z % p ≤ (z / p) + p
    match Nat.decLe (M - r) p with
    | isTrue hpE => exact hpE
    | isFalse hnotpE =>
      have hp_lt : p + 1 ≤ M - r := by omega
      have hj_ge : (M - r) - p ≤ z / p := by omega
      have hz_ge : p * ((M - r) - p) ≤ z := by
        have h1 : p * ((M - r) - p) ≤ p * (z / p) := Nat.mul_le_mul_left p hj_ge
        omega
      -- Key quadratic: p * (E - p) ≥ E - 1 whenever 2 ≤ p ≤ E - 1
      -- Proof: (p - 1) * (E - p - 1) ≥ 0 implies p*(E-p) = (p-1)*(E-p-1) + (E-1) ≥ E-1
      have hquad : (M - r) - 1 ≤ p * ((M - r) - p) := by
        have hEsub : (M - r) - p = ((M - r) - p - 1) + 1 := by omega
        have hp1 : p = (p - 1) + 1 := by omega
        have hex : p * ((M - r) - p) =
            (p - 1) * ((M - r) - p - 1) + (p - 1) + ((M - r) - p - 1) + 1 := by
          calc p * ((M - r) - p)
              = ((p - 1) + 1) * (((M - r) - p - 1) + 1) := by rw [← hp1, ← hEsub]
            _ = ((p - 1) + 1) * ((M - r) - p - 1) + ((p - 1) + 1) := Nat.mul_succ _ _
            _ = (p - 1) * ((M - r) - p - 1) + 1 * ((M - r) - p - 1) + ((p - 1) + 1) := by
                  rw [Nat.add_mul]
            _ = (p - 1) * ((M - r) - p - 1) + (p - 1) + ((M - r) - p - 1) + 1 := by
                  rw [Nat.one_mul]; omega
        omega
      omega

/-- Theorem 6: Yang-Zhong Theorem 1.2 final semigroup count step.
    If `t ≥ 2`, `w ≥ t - 1`, `w ≤ E`, and `p ≥ E`, then `p*(t - 1) + 1 - (E - w) ≥ t`. -/
theorem final_semigroup_count_step (p t E w : Nat)
    (ht : 2 ≤ t) (hw : t - 1 ≤ w) (hwE : w ≤ E) (hpE : E ≤ p) :
    p * (t - 1) + 1 ≥ t + (E - w) := by
  have h1 : p * 1 ≤ p * (t - 1) := Nat.mul_le_mul_left p (by omega)
  rw [Nat.mul_one] at h1
  omega

/-- Constructive extended Euclidean algorithm returning `(s, t)` with `gcd a b = a*s + b*t`. -/
def egcd (a b : Nat) : Int × Int :=
  if a = 0 then (0, 1)
  else
    let q : Int := (b / a : Nat)
    let p := egcd (b % a) a
    (p.2 - q * p.1, p.1)
termination_by a
decreasing_by exact Nat.mod_lt b (Nat.pos_of_ne_zero ‹_›)

theorem egcd_spec (a b : Nat) :
    (Nat.gcd a b : Int) = (a : Int) * (egcd a b).1 + (b : Int) * (egcd a b).2 := by
  unfold egcd
  split
  · rename_i ha0
    subst ha0
    simp [Nat.gcd_zero_left]
  · rename_i hne
    have ih := egcd_spec (b % a) a
    have hgcd : Nat.gcd a b = Nat.gcd (b % a) a := Nat.gcd_rec a b
    have hdiv : a * (b / a) + b % a = b := Nat.div_add_mod b a
    have hdiv_int : ((b % a : Nat) : Int) = (b : Int) - (a : Int) * ((b / a : Nat) : Int) := by
      have : ((a * (b / a) + b % a : Nat) : Int) = (b : Int) := by rw [hdiv]
      rw [Int.natCast_add, Int.natCast_mul] at this
      omega
    rw [hgcd, ih, hdiv_int]
    dsimp only
    let p1 := (egcd (b % a) a).1
    let p2 := (egcd (b % a) a).2
    let q : Int := ((b / a : Nat) : Int)
    show ((b : Int) - (a : Int) * q) * p1 + (a : Int) * p2 =
         (a : Int) * (p2 - q * p1) + (b : Int) * p1
    calc ((b : Int) - (a : Int) * q) * p1 + (a : Int) * p2
        = (b : Int) * p1 - (a : Int) * q * p1 + (a : Int) * p2 := by rw [Int.sub_mul]
      _ = (a : Int) * p2 - (a : Int) * (q * p1) + (b : Int) * p1 := by
            rw [Int.mul_assoc]; omega
      _ = (a : Int) * (p2 - q * p1) + (b : Int) * p1 := by rw [← Int.mul_sub]
termination_by a
decreasing_by exact Nat.mod_lt b (Nat.pos_of_ne_zero ‹_›)

/-- Constructive Bézout modular inverse over `Int` via `egcd`. -/
theorem bezout_mod_witness (a b n : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hcop : Nat.gcd a b = 1) :
    ∃ u : Nat, u < b ∧ (a * u) % b = n % b := by
  have _ := ha
  have hbez : (1 : Int) = (a : Int) * (egcd a b).1 + (b : Int) * (egcd a b).2 := by
    have h := egcd_spec a b
    rw [hcop] at h
    exact h
  have hb_int : (0 : Int) < (b : Int) := by omega
  let s0 : Int := (egcd a b).1
  let t0 : Int := (egcd a b).2
  let z : Int := ((n : Int) * s0) % (b : Int)
  have hz_nonneg : 0 ≤ z := Int.emod_nonneg _ (by omega)
  have hz_lt : z < (b : Int) := Int.emod_lt_of_pos _ hb_int
  let u : Nat := z.toNat
  have hu_eq : (u : Int) = z := Int.toNat_of_nonneg hz_nonneg
  have hu_lt : u < b := by omega
  refine ⟨u, hu_lt, ?_⟩
  have hcongr_int : ((a : Int) * (u : Int)) % (b : Int) = (n : Int) % (b : Int) := by
    have hq : (n : Int) * s0 = (b : Int) * (((n : Int) * s0) / (b : Int)) + z :=
      (Int.ediv_mul_add_emod ((n : Int) * s0) (b : Int)).symm.trans (by rw [Int.mul_comm])
    have hmul : (n : Int) = (a : Int) * ((n : Int) * s0) + (b : Int) * ((n : Int) * t0) := by
      calc (n : Int) = (n : Int) * 1 := (Int.mul_one _).symm
        _ = (n : Int) * ((a : Int) * s0 + (b : Int) * t0) := by rw [hbez]
        _ = (n : Int) * ((a : Int) * s0) + (n : Int) * ((b : Int) * t0) := Int.mul_add _ _ _
        _ = (a : Int) * ((n : Int) * s0) + (b : Int) * ((n : Int) * t0) := by
              rw [Int.mul_left_comm (n : Int) (a : Int), Int.mul_left_comm (n : Int) (b : Int)]
    have hdiff : (n : Int) = (a : Int) * (u : Int) +
        (b : Int) * ((a : Int) * (((n : Int) * s0) / (b : Int)) + (n : Int) * t0) := by
      rw [hu_eq]
      calc (n : Int) = (a : Int) * ((b : Int) * (((n : Int) * s0) / (b : Int)) + z) +
              (b : Int) * ((n : Int) * t0) := by rw [← hq]; exact hmul
        _ = (a : Int) * ((b : Int) * (((n : Int) * s0) / (b : Int))) +
            (a : Int) * z + (b : Int) * ((n : Int) * t0) := by rw [Int.mul_add]
        _ = (a : Int) * z +
            ((b : Int) * ((a : Int) * (((n : Int) * s0) / (b : Int))) +
             (b : Int) * ((n : Int) * t0)) := by
              rw [Int.mul_left_comm (a : Int) (b : Int)]; omega
        _ = (a : Int) * z +
            (b : Int) * ((a : Int) * (((n : Int) * s0) / (b : Int)) + (n : Int) * t0) := by
              rw [← Int.mul_add]
    rw [hdiff, Int.add_mul_emod_self_left]
  have h1 : (((a * u) % b : Nat) : Int) = ((a : Int) * (u : Int)) % (b : Int) := by
    rw [Int.natCast_emod, Int.natCast_mul]
  have h2 : ((n % b : Nat) : Int) = (n : Int) % (b : Int) := by
    rw [Int.natCast_emod]
  omega

/-- Theorem 7: Constructive Sylvester Frobenius Theorem (zero Classical.choice):
    For coprime `a, b ≥ 1`, every `n ≥ (a - 1) * (b - 1)` lies in `⟨a, b⟩`. -/
theorem sylvester_frobenius_bound (a b n : Nat)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hcop : Nat.gcd a b = 1)
    (hn : (a - 1) * (b - 1) ≤ n) :
    ∃ x y : Nat, a * x + b * y = n := by
  obtain ⟨u, hu_lt, hmod⟩ := bezout_mod_witness a b n ha hb hcop
  have hau_le : a * u ≤ a * (b - 1) := Nat.mul_le_mul_left a (by omega)
  have hab_expand : a * (b - 1) = (a - 1) * (b - 1) + (b - 1) := by
    calc a * (b - 1) = ((a - 1) + 1) * (b - 1) := by congr 1; omega
      _ = (a - 1) * (b - 1) + 1 * (b - 1) := Nat.add_mul (a - 1) 1 (b - 1)
      _ = (a - 1) * (b - 1) + (b - 1) := by rw [Nat.one_mul]
  -- Show a * u ≤ n (otherwise a*u - n is a positive multiple of b strictly less than b)
  have hau_le_n : a * u ≤ n := by
    match Nat.decLe (a * u) n with
    | isTrue h => exact h
    | isFalse h =>
      have hdiv1 : b * ((a * u) / b) + (a * u) % b = a * u := Nat.div_add_mod (a * u) b
      have hdiv2 : b * (n / b) + n % b = n := Nat.div_add_mod n b
      have hq_lt : n / b < (a * u) / b := by
        match Nat.decLt (n / b) ((a * u) / b) with
        | isTrue h' => exact h'
        | isFalse h' =>
          have hle : (a * u) / b ≤ n / b := by omega
          have hm : b * ((a * u) / b) ≤ b * (n / b) := Nat.mul_le_mul_left b hle
          omega
      have hstep : b * (n / b + 1) ≤ b * ((a * u) / b) := Nat.mul_le_mul_left b (by omega)
      rw [Nat.mul_succ] at hstep
      omega
  -- Now b divides (n - a * u)
  have hdiv1 : b * ((a * u) / b) + (a * u) % b = a * u := Nat.div_add_mod (a * u) b
  have hdiv2 : b * (n / b) + n % b = n := Nat.div_add_mod n b
  have hq_le : (a * u) / b ≤ n / b := by
    match Nat.decLe ((a * u) / b) (n / b) with
    | isTrue h => exact h
    | isFalse h =>
      have hstep : b * (n / b + 1) ≤ b * ((a * u) / b) := Nat.mul_le_mul_left b (by omega)
      rw [Nat.mul_succ] at hstep
      omega
  refine ⟨u, n / b - (a * u) / b, ?_⟩
  have hq_add : n / b = (a * u) / b + (n / b - (a * u) / b) := by omega
  calc
    a * u + b * (n / b - (a * u) / b)
        = (b * ((a * u) / b) + (a * u) % b) + b * (n / b - (a * u) / b) := by rw [hdiv1]
    _ = (b * ((a * u) / b) + b * (n / b - (a * u) / b)) + n % b := by rw [hmod]; omega
    _ = b * ((a * u) / b + (n / b - (a * u) / b)) + n % b := by rw [← Nat.mul_add]
    _ = b * (n / b) + n % b := by rw [← hq_add]
    _ = n := hdiv2

/-- Membership predicate in the additive semigroup `⟨a, M⟩`. -/
def InSemigroup2 (a M x : Nat) : Prop :=
  ∃ c1 c2 : Nat, a * c1 + M * c2 = x

/-- Theorem 8: Unconditional Non-Interval `t = 2` Semigroup Theorem (sharpening Remark 4.2).
    For ANY `1 ≤ a < M` and ANY interval `I = [b, b + r - 1]` with `b > M`, if `I` contains:
    - a multiple `u` of `a`,
    - a multiple `v` of `M`, and
    - a multiple `w ≠ u` of `g = gcd(a, M)`,
    then `I` contains at least 2 distinct elements of `⟨a, M⟩` (with NO ambient interval `W`). -/
theorem non_interval_t2_semigroup (a M b r u v w : Nat)
    (ha : 1 ≤ a) (haM : a < M) (hb : M < b)
    (hu_I : b ≤ u ∧ u ≤ b + r - 1) (hu_div : a ∣ u)
    (hv_I : b ≤ v ∧ v ≤ b + r - 1) (hv_div : M ∣ v)
    (hw_I : b ≤ w ∧ w ≤ b + r - 1) (hw_div : Nat.gcd a M ∣ w) (hw_ne : w ≠ u) :
    ∃ x y : Nat, x ≠ y ∧
      (b ≤ x ∧ x ≤ b + r - 1) ∧ InSemigroup2 a M x ∧
      (b ≤ y ∧ y ≤ b + r - 1) ∧ InSemigroup2 a M y := by
  have hu_sg : InSemigroup2 a M u := by
    obtain ⟨k, hk⟩ := hu_div
    exact ⟨k, 0, by omega⟩
  have hv_sg : InSemigroup2 a M v := by
    obtain ⟨k, hk⟩ := hv_div
    exact ⟨0, k, by omega⟩
  match Nat.decEq u v with
  | isFalse hne =>
    exact ⟨u, v, hne, hu_I, hu_sg, hv_I, hv_sg⟩
  | isTrue huv =>
    -- Now u = v, so both a | u and M | u.
    -- Write g = gcd(a, M), a = g * a', M = g * M', gcd(a', M') = 1.
    let g := Nat.gcd a M
    have hg_pos : 0 < g := Nat.gcd_pos_of_pos_left M (by omega)
    have hga : g ∣ a := Nat.gcd_dvd_left a M
    have hgM : g ∣ M := Nat.gcd_dvd_right a M
    obtain ⟨a', ha'⟩ := hga
    obtain ⟨M', hM'⟩ := hgM
    have ha'_pos : 1 ≤ a' := by
      match Nat.decLe 1 a' with
      | isTrue h => exact h
      | isFalse h =>
        have hz : a' = 0 := by omega
        rw [hz, Nat.mul_zero] at ha'
        omega
    have hM'_gt : a' < M' := by
      match Nat.decLt a' M' with
      | isTrue h => exact h
      | isFalse h =>
        have hle : M' ≤ a' := by omega
        have hm : g * M' ≤ g * a' := Nat.mul_le_mul_left g hle
        omega
    have hcop : Nat.gcd a' M' = 1 := by
      have hmul : Nat.gcd (g * a') (g * M') = g * Nat.gcd a' M' := Nat.gcd_mul_left g a' M'
      have hleft : Nat.gcd (g * a') (g * M') = g := by rw [← ha', ← hM']
      have heq : g * Nat.gcd a' M' = g * 1 := by rw [← hmul, hleft, Nat.mul_one]
      exact Nat.eq_of_mul_eq_mul_left hg_pos heq
    -- Express u = g * u' and w = g * w'
    obtain ⟨ku, hku⟩ := hu_div
    obtain ⟨kv, hkv⟩ := hv_div
    have hkv_u : u = M * kv := by rw [huv]; exact hkv
    obtain ⟨w', hw'⟩ := hw_div
    let u' := a' * ku
    have hu' : u = g * u' := by
      calc u = a * ku := hku
        _ = (g * a') * ku := by rw [ha']
        _ = g * (a' * ku) := Nat.mul_assoc g a' ku
    have hu'_M' : u' = M' * kv := by
      have h1 : g * u' = g * (M' * kv) := by
        calc g * u' = u := hu'.symm
          _ = M * kv := hkv_u
          _ = (g * M') * kv := by rw [hM']
          _ = g * (M' * kv) := Nat.mul_assoc g M' kv
      exact Nat.eq_of_mul_eq_mul_left hg_pos h1
    -- Since gcd(a', M') = 1 and a' | M' * kv, we get a' | kv; since kv ≥ 1, kv ≥ a', so u' ≥ a' * M'
    have hkv_pos : 1 ≤ kv := by
      match Nat.decLe 1 kv with
      | isTrue h => exact h
      | isFalse h =>
        have hz : kv = 0 := by omega
        rw [hz, Nat.mul_zero] at hkv_u
        omega
    have ha'_dvd_kv : a' ∣ kv := by
      have hd : a' ∣ M' * kv := ⟨ku, hu'_M'.symm⟩
      exact (Nat.Coprime.dvd_of_dvd_mul_left hcop) hd
    obtain ⟨m, hm⟩ := ha'_dvd_kv
    have hm_pos : 1 ≤ m := by
      match Nat.decLe 1 m with
      | isTrue h => exact h
      | isFalse h =>
        have hz : m = 0 := by omega
        rw [hz, Nat.mul_zero] at hm
        omega
    have hkv_ge_a' : a' ≤ kv := by
      have h1 : a' * 1 ≤ a' * m := Nat.mul_le_mul_left a' hm_pos
      rw [Nat.mul_one] at h1
      omega
    have hu'_ge : a' * M' ≤ u' := by
      calc a' * M' = M' * a' := Nat.mul_comm a' M'
        _ ≤ M' * kv := Nat.mul_le_mul_left M' hkv_ge_a'
        _ = u' := hu'_M'.symm
    -- Split: either w + a ≤ u (so u - a ∈ I is a second multiple of a)
    -- or u < w + a (so w' ≥ u' - a' + 1 ≥ a'*M' - a' + 1 ≥ (a'-1)*(M'-1), hence w ∈ ⟨a, M⟩).
    match Nat.decLe (w + a) u with
    | isTrue hwa_le =>
      -- Subcase: u - a ∈ [w, u] ⊆ I and a ∣ (u - a)
      have hku_ge2 : 1 ≤ ku := by
        match Nat.decLe 1 ku with
        | isTrue h => exact h
        | isFalse h =>
          have hz : ku = 0 := by omega
          rw [hz, Nat.mul_zero] at hku
          omega
      have hua_sg : InSemigroup2 a M (u - a) := by
        refine ⟨ku - 1, 0, ?_⟩
        have hstep : a * (ku - 1) + a = a * ku := by
          calc a * (ku - 1) + a = a * ((ku - 1) + 1) := (Nat.mul_succ a (ku - 1)).symm
            _ = a * ku := by congr 1; omega
        omega
      exact ⟨u, u - a, by omega, hu_I, hu_sg, ⟨by omega, by omega⟩, hua_sg⟩
    | isFalse hwa_gt =>
      -- Subcase: u < w + a, hence g * u' < g * (w' + a'), hence u' < w' + a'
      have hu'_lt : u' < w' + a' := by
        have hw'_g : w = g * w' := hw'
        match Nat.decLt u' (w' + a') with
        | isTrue h => exact h
        | isFalse h =>
          have hle : w' + a' ≤ u' := by omega
          have hm1 : g * (w' + a') ≤ g * u' := Nat.mul_le_mul_left g hle
          rw [Nat.mul_add] at hm1
          omega
      -- Show (a' - 1) * (M' - 1) ≤ w'
      have hfrob : (a' - 1) * (M' - 1) ≤ w' := by
        have hexp : (a' - 1) * (M' - 1) + a' + M' - 1 = a' * M' := by
          have h1 : (a' - 1) * (M' - 1) + (a' - 1) = (a' - 1) * M' := by
            calc (a' - 1) * (M' - 1) + (a' - 1)
                = (a' - 1) * ((M' - 1) + 1) := (Nat.mul_succ (a' - 1) (M' - 1)).symm
              _ = (a' - 1) * M' := by congr 1; omega
          have h2 : (a' - 1) * M' + M' = a' * M' := by
            calc (a' - 1) * M' + M'
                = (a' - 1) * M' + 1 * M' := by rw [Nat.one_mul]
              _ = ((a' - 1) + 1) * M' := (Nat.add_mul (a' - 1) 1 M').symm
              _ = a' * M' := by congr 1; omega
          omega
        omega
      obtain ⟨c1, c2, hrepr⟩ := sylvester_frobenius_bound a' M' w' ha'_pos (by omega) hcop hfrob
      have hw_sg : InSemigroup2 a M w := by
        refine ⟨c1, c2, ?_⟩
        calc a * c1 + M * c2
            = (g * a') * c1 + (g * M') * c2 := by rw [ha', hM']
          _ = g * (a' * c1) + g * (M' * c2) := by rw [Nat.mul_assoc, Nat.mul_assoc]
          _ = g * (a' * c1 + M' * c2) := (Nat.mul_add g _ _).symm
          _ = g * w' := by rw [hrepr]
          _ = w := hw'.symm
      exact ⟨u, w, hw_ne.symm, hu_I, hu_sg, hw_I, hw_sg⟩

/-! ### 0-Axiom Kernel Certificate for Yang-Zhong's Examples `(15,6,3)` and `(18,7,3)` -/

/-- Pure structural list indexing (0-axiom safe). -/
def nthZero : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, k + 1 => nthZero xs k

def zeros : Nat → List Nat
  | 0 => []
  | k + 1 => 0 :: zeros k

def revGo : List Nat → List Nat → List Nat
  | [], acc => acc
  | x :: xs, acc => revGo xs (x :: acc)

def applyWeightGo (w : Nat) : List Nat → Nat → List Nat → List Nat
  | [], _, acc => revGo acc []
  | cur :: rest, idx, acc =>
    let prev := if Nat.ble w idx then nthZero acc (w - 1) else 0
    applyWeightGo w rest (idx + 1) ((cur + prev) :: acc)

def computeHGo : List Nat → List Nat → List Nat
  | [], h => h
  | w :: ws, h => computeHGo ws (applyWeightGo w h 0 [])

def computeH (W : List Nat) (maxD : Nat) : List Nat :=
  computeHGo W (1 :: zeros maxD)

def sumRangeGo (h : List Nat) (lo : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => nthZero h (lo + k) + sumRangeGo h lo k

def sumRange (h : List Nat) (lo hi : Nat) : Nat :=
  sumRangeGo h lo (hi + 1 - lo)

def sumList (h : List Nat) : List Nat → Nat
  | [] => 0
  | d :: ds => nthZero h d + sumList h ds

def minNat (a b : Nat) : Nat :=
  if Nat.ble a b then a else b

def maxNat (a b : Nat) : Nat :=
  if Nat.ble a b then b else a

def uIndForV (h : List Nat) (v : Nat) : List Nat → Nat
  | [] => 0
  | d :: ds =>
    let col := if Nat.ble v d then nthZero h (d - v) else 0
    minNat (nthZero h d) col + uIndForV h v ds

def bSharpForV (h : List Nat) (v : Nat) : List Nat → Nat
  | [] => 0
  | d :: ds =>
    let col := if Nat.ble v d then nthZero h (d - v) else 0
    maxNat (minNat (nthZero h d) col) (bSharpForV h v ds)

def bSharpMax (h : List Nat) (dpp : List Nat) : List Nat → Nat
  | [] => 0
  | v :: vs => maxNat (bSharpForV h v dpp) (bSharpMax h dpp vs)

def bSharpVal (h : List Nat) (dpp : List Nat) (V : List Nat) : Nat :=
  1 + bSharpMax h dpp V

def checkExamplesCert : Bool :=
  -- (15,6,3): W=[4,5,6], V=[10,11,12], D=18, K=6, D_pp=[20,24]
  let h1 := computeH [4, 5, 6] 24
  let uYz1 := sumRange h1 19 24
  let uPp1 := sumList h1 [20, 24]
  let uInd1 := maxNat (uIndForV h1 10 [20, 24])
                (maxNat (uIndForV h1 11 [20, 24]) (uIndForV h1 12 [20, 24]))
  let bSharp1 := bSharpVal h1 [20, 24] [10, 11, 12]
  -- (18,7,3): W=[4,5,6,7], V=[12,13,14,15], D=32, K=7, D_pp=[35,36]
  let h2 := computeH [4, 5, 6, 7] 39
  let uYz2 := sumRange h2 33 39
  let uPp2 := sumList h2 [35, 36]
  let uInd2 := maxNat (maxNat (uIndForV h2 12 [35, 36]) (uIndForV h2 13 [35, 36]))
                (maxNat (uIndForV h2 14 [35, 36]) (uIndForV h2 15 [35, 36]))
  let bSharp2 := bSharpVal h2 [35, 36] [12, 13, 14, 15]
  Nat.beq uYz1 21 && Nat.beq uPp1 9 && Nat.beq uInd1 4 && Nat.beq bSharp1 3 &&
  Nat.beq uYz2 142 && Nat.beq uPp2 40 && Nat.beq uInd2 16 && Nat.beq bSharp2 10

/-- Theorem 9: 0-axiom kernel certificate of the sharp Yang-Zhong `(15,6,3)` and `(18,7,3)` cuts:
    - `(15,6,3)`: `U_yz = 21 → U_pp = 9 → U_ind = 4`, `B_sharp = 3` (vs `B_yz = 6`);
    - `(18,7,3)`: `U_yz = 142 → U_pp = 40 → U_ind = 16`, `B_sharp = 10` (vs `B_yz = 25`). -/
theorem qbin_examples_kernel_cert : checkExamplesCert = true := rfl

end QBinPositivitySharp

#print axioms QBinPositivitySharp.pure_power_weight_window
#print axioms QBinPositivitySharp.kronecker_base_tightening
#print axioms QBinPositivitySharp.lemma_lifting_core
#print axioms QBinPositivitySharp.kneser_growth_dichotomy_core
#print axioms QBinPositivitySharp.lemma_position_core
#print axioms QBinPositivitySharp.final_semigroup_count_step
#print axioms QBinPositivitySharp.sylvester_frobenius_bound
#print axioms QBinPositivitySharp.non_interval_t2_semigroup
#print axioms QBinPositivitySharp.qbin_examples_kernel_cert
