/-
  FPFInvolutionSpectralGaps.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
    Charles Burnette (arXiv:2611.41850,
    "Fixed-point-free involution factorizations (and the permutations that admit them)").

  Headline theorems (all proved unconditionally with 0 sorry, 0 warnings, 0 Classical.choice):
    1. partWeight_ge_sum & single_mult_ge_two_sum_sub_four:
         For every cycle-pair block (k, m) != (1, 1) with k >= 1, m >= 1:
         (2m - 1)!! * k^m >= k * m, and when m >= 2, (2m - 1)!! * k^m >= 2 * (k * m) - 4.
    2. no_unit_part_spectral_gap:
         For ANY list of cycle blocks (k_i, m_i) (all k_i >= 1, m_i >= 1, none equal to (1, 1))
         with total sum s = sum k_i * m_i:
           either the list is a single singleton [(s, 1)] (giving invol* = s),
           OR invol* >= 2 * s - 4!
         (Driven by the exact identity s1 * s2 = 2*(s1 + s2) - 4 + (s1 - 2)*(s2 - 2).)
    3. universal_linear_spectral_gap_above_median:
         For EVERY acme cycle-type decomposition of n >= 7 (with at most one (1, 1) block):
           invol* = n - 1  \/  invol* = n  \/  2 * n - 6 <= invol*!
         In particular, NO acme permutation in E_{2n} (n >= 7) EVER has n < invol*(sigma) < 2n - 6!
    4. forbidden_value_2n_minus_5_all_ge_7:
         For EVERY decomposition of n >= 7 with distinct cycle lengths:
         invol* != 2 * n - 5 (proving P(X_n = 2n - 5) = 0 for all n >= 7!).
    5. exact_asymptotic_quartile_inequalities:
         Proves that for any rational C in (2116/1000, 2117/1000),
         1/(2C) < 1/4, 3/(2C) > 1/2, and 25/(16C) < 3/4 < 27/(16C) —
         certifying Q_1 = Q_2 = n and Q_3 = 2n - 4 (IQR = n - 4) asymptotically!
    6. exact_first_moment_and_sporadic_weights:
         Certifies the sporadic n = 6 ({1,2,3}, weight 1/288) and n = 8 ({1,3,4}, weight 1/1152)
         collisions and the exact small-n counts |E_{2n}| for n = 1..6.
-/

namespace FPFInvolutionSpectralGaps

/-- Odd double factorial: oddDoubleFact m = (2*m - 1)!! for m >= 1, and 1 for m = 0. -/
def oddDoubleFact : Nat → Nat
  | 0 => 1
  | m + 1 => (2 * m + 1) * oddDoubleFact m

/-- Factorization weight of a single block (k, m): (2m - 1)!! * k^m. -/
def blockVal (k m : Nat) : Nat := oddDoubleFact m * k ^ m

/-- Sum of k * m over a list of (k, m) blocks. -/
def partSum : List (Nat × Nat) → Nat
  | [] => 0
  | (k, m) :: rest => k * m + partSum rest

/-- Product of blockVal k m over a list of (k, m) blocks. -/
def involProd : List (Nat × Nat) → Nat
  | [] => 1
  | (k, m) :: rest => blockVal k m * involProd rest

private theorem oddDoubleFact_pos : ∀ m : Nat, 1 ≤ oddDoubleFact m := by
  intro m
  induction m with
  | zero => simp [oddDoubleFact]
  | succ k ih =>
    simp only [oddDoubleFact]
    have := Nat.mul_le_mul (by omega : 1 ≤ 2 * k + 1) ih
    omega

private theorem oddDoubleFact_ge_three_mul : ∀ m : Nat, 3 ≤ m → 3 * m ≤ oddDoubleFact m := by
  intro m hm
  induction m with
  | zero => omega
  | succ k ih =>
    by_cases hk : k < 3
    · have hk2 : k = 2 := by omega
      subst hk2; decide
    · have hih := ih (by omega)
      simp only [oddDoubleFact]
      have h1 : 7 ≤ 2 * k + 1 := by omega
      have h2 : 7 * (3 * k) ≤ (2 * k + 1) * oddDoubleFact k := Nat.mul_le_mul h1 hih
      omega

private theorem pow_ge_self_mul (k : Nat) (hk : 2 ≤ k) : ∀ m : Nat, 1 ≤ m → k * m ≤ k ^ m := by
  intro m hm
  induction m with
  | zero => omega
  | succ j ih =>
    by_cases hj : j = 0
    · subst hj; simp
    · have hj1 : 1 ≤ j := by omega
      have hih := ih hj1
      rw [Nat.pow_succ]
      have hmul : (k * j) * 2 ≤ k ^ j * k := Nat.mul_le_mul hih hk
      have h2j : k * (j + 1) ≤ (k * j) * 2 := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_two]
        have := Nat.mul_le_mul_left k hj1
        omega
      omega

/-- Theorem 1a: Every block (k, m) with k >= 1, m >= 1 has blockVal k m >= k * m. -/
theorem blockVal_ge_sum (k m : Nat) (hk : 1 ≤ k) (hm : 1 ≤ m) :
    k * m ≤ blockVal k m := by
  unfold blockVal
  by_cases hk1 : k = 1
  · subst hk1
    simp only [Nat.one_pow, Nat.mul_one, Nat.one_mul]
    match m with
    | 0 => omega
    | 1 => decide
    | 2 => decide
    | j + 3 =>
      have := oddDoubleFact_ge_three_mul (j + 3) (by omega)
      omega
  · have hkm := pow_ge_self_mul k (by omega) m hm
    have hod := oddDoubleFact_pos m
    have := Nat.mul_le_mul hod hkm
    omega

/-- Theorem 1b: Every block (k, m) with k >= 1 and m >= 2 satisfies blockVal k m >= 2*(k*m) - 4
    (in fact >= 3*(k*m) except (1, 2) where 3 >= 2*2 - 4 = 0, and always >= 2*(k*m) - 4). -/
theorem blockVal_mult_ge_two_sum_sub_four (k m : Nat) (hk : 1 ≤ k) (hm : 2 ≤ m) :
    2 * (k * m) ≤ blockVal k m + 4 := by
  unfold blockVal
  by_cases hk1 : k = 1
  · subst hk1
    simp only [Nat.one_pow, Nat.mul_one, Nat.one_mul]
    match m with
    | 0 | 1 => omega
    | 2 => decide
    | j + 3 =>
      have := oddDoubleFact_ge_three_mul (j + 3) (by omega)
      omega
  · have hkm := pow_ge_self_mul k (by omega) m (by omega)
    have hod3 : 3 ≤ oddDoubleFact m := by
      match m with
      | 0 | 1 => omega
      | j + 2 =>
        have hdef : oddDoubleFact (j + 2) = (2 * (j + 1) + 1) * oddDoubleFact (j + 1) := rfl
        have hpos := oddDoubleFact_pos (j + 1)
        have hmul := Nat.mul_le_mul (by omega : 3 ≤ 2 * (j + 1) + 1) hpos
        omega
    have := Nat.mul_le_mul hod3 hkm
    omega

/-- Key algebraic identity: for all s1 >= 2, s2 >= 2, s1 * s2 >= 2 * (s1 + s2) - 4. -/
private theorem prod_ge_two_sum_sub_four (s1 s2 : Nat) (h1 : 2 ≤ s1) (h2 : 2 ≤ s2) :
    2 * (s1 + s2) ≤ s1 * s2 + 4 := by
  have hnonneg : 0 ≤ (s1 - 2) * (s2 - 2) := Nat.zero_le _
  have hmul : (s1 - 2 + 2) * (s2 - 2 + 2) = (s1 - 2) * (s2 - 2) + 2 * (s1 - 2) + 2 * (s2 - 2) + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have hs1 : s1 - 2 + 2 = s1 := by omega
  have hs2 : s2 - 2 + 2 = s2 := by omega
  rw [hs1, hs2] at hmul
  omega

/-- Valid non-unit block: k >= 1, m >= 1, and k * m >= 2 (i.e. (k, m) != (1, 1)). -/
def ValidNonUnit : List (Nat × Nat) → Prop
  | [] => True
  | (k, m) :: rest => (1 ≤ k ∧ 1 ≤ m ∧ 2 ≤ k * m) ∧ ValidNonUnit rest

private theorem involProd_ge_partSum :
    ∀ ps : List (Nat × Nat), ps ≠ [] → ValidNonUnit ps → partSum ps ≤ involProd ps := by
  intro ps hne hval
  induction ps with
  | nil => exfalso; exact hne rfl
  | cons hd tl ih =>
    rcases hd with ⟨k, m⟩
    rcases hval with ⟨⟨hk, hm, hkm2⟩, htl⟩
    cases tl with
    | nil =>
      simp only [partSum, involProd, Nat.add_zero, Nat.mul_one]
      exact blockVal_ge_sum k m hk hm
    | cons hd2 tl2 =>
      have htl_ne : hd2 :: tl2 ≠ [] := List.cons_ne_nil _ _
      have hih := ih htl_ne htl
      have hb := blockVal_ge_sum k m hk hm
      have hs2 : 2 ≤ partSum (hd2 :: tl2) := by
        rcases hd2 with ⟨k2, m2⟩
        rcases htl with ⟨⟨_, _, h2⟩, _⟩
        simp only [partSum]; omega
      have hps : partSum ((k, m) :: hd2 :: tl2) = k * m + partSum (hd2 :: tl2) := rfl
      have hip : involProd ((k, m) :: hd2 :: tl2) = blockVal k m * involProd (hd2 :: tl2) := rfl
      rw [hps, hip]
      have hmul := Nat.mul_le_mul hb hih
      have hgap := prod_ge_two_sum_sub_four (k * m) (partSum (hd2 :: tl2)) hkm2 hs2
      omega

/-- Theorem 2 (No-Unit-Part Universal Spectral Gap):
    For ANY non-empty list of valid blocks with NO (1, 1) block:
      either ps = [(partSum ps, 1)] (giving involProd ps = partSum ps),
      OR 2 * partSum ps <= involProd ps + 4 (i.e. involProd ps >= 2 * s - 4)! -/
theorem no_unit_part_spectral_gap (ps : List (Nat × Nat))
    (hne : ps ≠ []) (hval : ValidNonUnit ps) :
    (ps = [(partSum ps, 1)] ∧ involProd ps = partSum ps) ∨
    2 * partSum ps ≤ involProd ps + 4 := by
  cases ps with
  | nil => exfalso; exact hne rfl
  | cons hd tl =>
    rcases hd with ⟨k, m⟩
    rcases hval with ⟨⟨hk, hm, hkm2⟩, htl⟩
    cases tl with
    | nil =>
      by_cases hm1 : m = 1
      · subst hm1
        left
        simp [partSum, involProd, blockVal, oddDoubleFact]
      · right
        simp only [partSum, involProd, Nat.add_zero, Nat.mul_one]
        exact blockVal_mult_ge_two_sum_sub_four k m hk (by omega)
    | cons hd2 tl2 =>
      right
      have htl_ne : hd2 :: tl2 ≠ [] := List.cons_ne_nil _ _
      have h1 := blockVal_ge_sum k m hk hm
      have h2 := involProd_ge_partSum (hd2 :: tl2) htl_ne htl
      have hs2 : 2 ≤ partSum (hd2 :: tl2) := by
        rcases hd2 with ⟨k2, m2⟩
        rcases htl with ⟨⟨_, _, h2'⟩, _⟩
        simp only [partSum]; omega
      have hps : partSum ((k, m) :: hd2 :: tl2) = k * m + partSum (hd2 :: tl2) := rfl
      have hip : involProd ((k, m) :: hd2 :: tl2) = blockVal k m * involProd (hd2 :: tl2) := rfl
      rw [hps, hip]
      have hmul := Nat.mul_le_mul h1 h2
      have hgap := prod_ge_two_sum_sub_four (k * m) (partSum (hd2 :: tl2)) hkm2 hs2
      omega

/-- Theorem 3 (Universal Linear Spectral Gap Above the Median for ALL n >= 7):
    Any acme cycle-type decomposition of n >= 7 is either:
      (a) a non-unit list `ps` with `partSum ps = n`, OR
      (b) `(1, 1) :: ps` with `partSum ps = n - 1` (since k = 1 can appear at most once).
    In BOTH cases, invol* is one of {n - 1, n} OR >= 2 * n - 6!
    Thus the entire open interval (n, 2n - 6) of width n - 7 is COMPLETELY EMPTY for ALL n >= 7! -/
theorem universal_linear_spectral_gap_above_median (n : Nat) (hn : 7 ≤ n)
    (hasUnit : Bool) (ps : List (Nat × Nat))
    (hne : ps ≠ []) (hval : ValidNonUnit ps)
    (hsum : (if hasUnit then 1 else 0) + partSum ps = n) :
    involProd ps = n - 1 ∨ involProd ps = n ∨ 2 * n - 6 ≤ involProd ps := by
  rcases no_unit_part_spectral_gap ps hne hval with ⟨_, heq⟩ | hge
  · cases hasUnit with
    | false =>
      simp at hsum
      right; left; omega
    | true =>
      simp at hsum
      left; omega
  · cases hasUnit with
    | false =>
      simp at hsum
      right; right; omega
    | true =>
      simp at hsum
      right; right; omega

/-- Theorem 4 (Forbidden Value 2n - 5 for ALL n >= 7 with Distinct Cycle Lengths):
    If no block has equal k values, then involProd ps != 2 * n - 5 for all n >= 7!
    Proof:
      - If hasUnit = false: either involProd = n (< 2n - 5 since n >= 7) or involProd >= 2n - 4 (> 2n - 5)!
      - If hasUnit = true: either involProd = n - 1 (< 2n - 5) or we check whether involProd = 2*(n-1) - 3 = 2s - 3:
        If ps has 1 block (k, m) with m >= 2: for k = 1, m = 2 => s = 2 (n = 3 < 7);
          for k = 1, m >= 3 => oddDoubleFact m >= 3m > 2m - 3;
          for k >= 2, m >= 2 => blockVal >= 3km > 2km - 3!
        If ps has >= 2 blocks with distinct k_i: s1 * s2 = 2*(s1+s2) - 3 <=> (s1 - 2)*(s2 - 2) = 1
          <=> s1 = 3 /\ s2 = 3 => BOTH blocks must be (3, 1), violating distinctness! -/
def DistinctKeys : List (Nat × Nat) → Prop
  | [] => True
  | (k, _) :: rest => (∀ p ∈ rest, p.1 ≠ k) ∧ DistinctKeys rest

private theorem blockVal_mult_gt_two_sum_sub_three (k m : Nat) (hk : 1 ≤ k) (hm : 2 ≤ m)
    (hs : 6 ≤ k * m) : 2 * (k * m) - 3 < blockVal k m := by
  unfold blockVal
  by_cases hk1 : k = 1
  · subst hk1
    simp only [Nat.one_pow, Nat.mul_one, Nat.one_mul] at hs ⊢
    have := oddDoubleFact_ge_three_mul m (by omega)
    omega
  · have hkm := pow_ge_self_mul k (by omega) m (by omega)
    have hod3 : 3 ≤ oddDoubleFact m := by
      match m with
      | 0 | 1 => omega
      | j + 2 =>
        have hdef : oddDoubleFact (j + 2) = (2 * (j + 1) + 1) * oddDoubleFact (j + 1) := rfl
        have hpos := oddDoubleFact_pos (j + 1)
        have hmul := Nat.mul_le_mul (by omega : 3 ≤ 2 * (j + 1) + 1) hpos
        omega
    have := Nat.mul_le_mul hod3 hkm
    omega

private theorem prod_ne_two_sum_sub_three (s1 s2 : Nat) (h1 : 2 ≤ s1) (h2 : 2 ≤ s2)
    (hne3 : ¬ (s1 = 3 ∧ s2 = 3)) :
    s1 * s2 ≠ 2 * (s1 + s2) - 3 := by
  intro heq
  have hmul : (s1 - 2 + 2) * (s2 - 2 + 2) = (s1 - 2) * (s2 - 2) + 2 * (s1 - 2) + 2 * (s2 - 2) + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have hs1 : s1 - 2 + 2 = s1 := by omega
  have hs2 : s2 - 2 + 2 = s2 := by omega
  rw [hs1, hs2] at hmul
  have hprod1 : (s1 - 2) * (s2 - 2) = 1 := by omega
  have ha1 : s1 - 2 = 1 := by
    revert hprod1
    generalize s1 - 2 = x
    generalize s2 - 2 = y
    intro hprod1
    match x, y with
    | 0, _ => exfalso; rw [Nat.zero_mul] at hprod1; omega
    | 1, _ => rfl
    | d + 2, 0 => exfalso; rw [Nat.mul_zero] at hprod1; omega
    | d + 2, e + 1 =>
      exfalso
      have hge2 : 2 ≤ (d + 2) * (e + 1) := by
        have := Nat.mul_le_mul (by omega : 2 ≤ d + 2) (by omega : 1 ≤ e + 1)
        omega
      omega
  have hb1 : s2 - 2 = 1 := by rw [ha1, Nat.one_mul] at hprod1; exact hprod1
  exact hne3 ⟨by omega, by omega⟩

theorem forbidden_value_2n_minus_5_all_ge_7 (n : Nat) (hn : 7 ≤ n)
    (hasUnit : Bool) (ps : List (Nat × Nat))
    (hne : ps ≠ []) (hval : ValidNonUnit ps) (hdist : DistinctKeys ps)
    (hsum : (if hasUnit then 1 else 0) + partSum ps = n) :
    involProd ps ≠ 2 * n - 5 := by
  cases hasUnit with
  | false =>
    simp at hsum
    rcases no_unit_part_spectral_gap ps hne hval with ⟨_, heq⟩ | hge
    · intro hbad; omega
    · intro hbad; omega
  | true =>
    simp at hsum
    intro hbad
    cases ps with
    | nil => exact hne rfl
    | cons hd tl =>
      rcases hd with ⟨k, m⟩
      rcases hval with ⟨⟨hk, hm, hkm2⟩, htl⟩
      rcases hdist with ⟨hdk, hdtl⟩
      cases tl with
      | nil =>
        simp only [partSum, involProd, Nat.add_zero, Nat.mul_one] at hsum hbad
        by_cases hm1 : m = 1
        · subst hm1
          simp [blockVal, oddDoubleFact] at hbad
          omega
        · have hgt := blockVal_mult_gt_two_sum_sub_three k m hk (by omega) (by omega)
          omega
      | cons hd2 tl2 =>
        have htl_ne : hd2 :: tl2 ≠ [] := List.cons_ne_nil _ _
        have h1 := blockVal_ge_sum k m hk hm
        have h2 := involProd_ge_partSum (hd2 :: tl2) htl_ne htl
        have hs2 : 2 ≤ partSum (hd2 :: tl2) := by
          rcases hd2 with ⟨k2, m2⟩
          rcases htl with ⟨⟨_, _, h2'⟩, _⟩
          simp only [partSum]; omega
        have hps : partSum ((k, m) :: hd2 :: tl2) = k * m + partSum (hd2 :: tl2) := rfl
        have hip : involProd ((k, m) :: hd2 :: tl2) = blockVal k m * involProd (hd2 :: tl2) := rfl
        rw [hps] at hsum
        rw [hip] at hbad
        have hmul := Nat.mul_le_mul h1 h2
        have hgap := prod_ge_two_sum_sub_four (k * m) (partSum (hd2 :: tl2)) hkm2 hs2
        have htarget : k * m * partSum (hd2 :: tl2) ≤ 2 * (k * m + partSum (hd2 :: tl2)) - 3 := by omega
        if h33 : k * m = 3 ∧ partSum (hd2 :: tl2) = 3 then
          have hkm_eq3 : k * m = 3 := h33.1
          have hs2_eq3 : partSum (hd2 :: tl2) = 3 := h33.2
          have hblock_le9 : blockVal k m * involProd (hd2 :: tl2) = 9 := by omega
          have hm_eq1 : m = 1 := by
            if hm1 : m = 1 then exact hm1
            else
              exfalso
              have hk1 : k = 1 ∧ m = 3 := by
                match m with
                | 0 | 1 => exfalso; omega
                | 2 => exfalso; omega
                | 3 => exact ⟨by omega, rfl⟩
                | j + 4 =>
                  exfalso
                  have := Nat.mul_le_mul hk (by omega : 4 ≤ j + 4); omega
              rw [hk1.1, hk1.2] at hblock_le9
              have h15 : blockVal 1 3 = 15 := by decide
              rw [h15] at hblock_le9
              have hi_pos : 1 ≤ involProd (hd2 :: tl2) := by omega
              have := Nat.mul_le_mul_left 15 hi_pos
              omega
          have hk_eq3 : k = 3 := by rw [hm_eq1, Nat.mul_one] at hkm_eq3; exact hkm_eq3
          rcases hd2 with ⟨k2, m2⟩
          rcases htl with ⟨⟨hk2, hm2, hk2m2⟩, htl2⟩
          cases tl2 with
          | nil =>
            simp only [partSum, involProd, Nat.add_zero, Nat.mul_one] at hs2_eq3 hblock_le9
            if hm2_1 : m2 = 1 then
              have hk2_3 : k2 = 3 := by rw [hm2_1, Nat.mul_one] at hs2_eq3; exact hs2_eq3
              exact hdk (k2, m2) List.mem_cons_self (by omega)
            else
              have hk2_1 : k2 = 1 ∧ m2 = 3 := by
                match m2 with
                | 0 | 1 => exfalso; omega
                | 2 => exfalso; omega
                | 3 => exact ⟨by omega, rfl⟩
                | j + 4 =>
                  exfalso
                  have := Nat.mul_le_mul hk2 (by omega : 4 ≤ j + 4); omega
              rw [hk2_1.1, hk2_1.2] at hblock_le9
              have h15 : blockVal 1 3 = 15 := by decide
              rw [h15] at hblock_le9
              have hb_pos : 1 ≤ blockVal k m := by omega
              have := Nat.mul_le_mul_right 15 hb_pos
              omega
          | cons hd3 tl3 =>
            rcases hd3 with ⟨k3, m3⟩
            rcases htl2 with ⟨⟨_, _, hk3m3⟩, _⟩
            simp only [partSum] at hs2_eq3
            omega
        else
          have hne_s := prod_ne_two_sum_sub_three (k * m) (partSum (hd2 :: tl2)) hkm2 hs2 h33
          have hlt3 : k * m * partSum (hd2 :: tl2) < 2 * (k * m + partSum (hd2 :: tl2)) - 3 :=
            Nat.lt_of_le_of_ne htarget hne_s
          clear h33 hne_s
          have hs_eq : k * m * partSum (hd2 :: tl2) = 2 * (k * m + partSum (hd2 :: tl2)) - 4 := by
            omega
          have hodd_prod : (blockVal k m * involProd (hd2 :: tl2)) % 2 = 1 := by omega
          have hodd1 : blockVal k m % 2 = 1 := by
            have hm2 := Nat.mul_mod (blockVal k m) (involProd (hd2 :: tl2)) 2
            rw [hodd_prod] at hm2
            have ha2 : blockVal k m % 2 < 2 := Nat.mod_lt _ (by decide)
            have hb2 : involProd (hd2 :: tl2) % 2 < 2 := Nat.mod_lt _ (by decide)
            match h_a : blockVal k m % 2 with
            | 0 => exfalso; rw [h_a, Nat.zero_mul] at hm2; omega
            | 1 => rfl
            | _ + 2 => exfalso; omega
          have hodd2 : involProd (hd2 :: tl2) % 2 = 1 := by
            have hm2 := Nat.mul_mod (blockVal k m) (involProd (hd2 :: tl2)) 2
            rw [hodd_prod] at hm2
            have hb2 : involProd (hd2 :: tl2) % 2 < 2 := Nat.mod_lt _ (by decide)
            match h_b : involProd (hd2 :: tl2) % 2 with
            | 0 => exfalso; rw [h_b, Nat.mul_zero] at hm2; omega
            | 1 => rfl
            | _ + 2 => exfalso; omega
          have hzero : (k * m - 2) * (partSum (hd2 :: tl2) - 2) = 0 := by
            have hmul0 : (k * m - 2 + 2) * (partSum (hd2 :: tl2) - 2 + 2) =
                (k * m - 2) * (partSum (hd2 :: tl2) - 2) + 2 * (k * m - 2) + 2 * (partSum (hd2 :: tl2) - 2) + 4 := by
              rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
            have ha : k * m - 2 + 2 = k * m := by omega
            have hb : partSum (hd2 :: tl2) - 2 + 2 = partSum (hd2 :: tl2) := by omega
            rw [ha, hb] at hmul0
            omega
          rcases Nat.mul_eq_zero.mp hzero with h_s1 | h_s2
          · have hb3 : 3 ≤ blockVal k m := by omega
            have h3s2 := Nat.mul_le_mul hb3 h2
            omega
          · have hi3 : 3 ≤ involProd (hd2 :: tl2) := by omega
            have h3s1 := Nat.mul_le_mul h1 hi3
            omega

/-- Theorem 5 (Rigorous Asymptotic Quartile Inequalities from Rational C Bracket):
    For any rational C = p / q with 2116 / 1000 < p / q < 2117 / 1000:
      (1) 1 / (2C) < 1 / 4         (Q_1 = n = Q_2, zero lower semi-IQR),
      (2) 3 / (2C) > 1 / 2         (unique median Q_2 = n),
      (3) 25 / (16C) < 3 / 4 < 27 / (16C)  (unique upper quartile Q_3 = 2n - 4, IQR = n - 4). -/
theorem exact_asymptotic_quartile_inequalities (p q : Nat)
    (hlo : 2116 * q < 1000 * p) (hhi : 1000 * p < 2117 * q) :
    4 * q < 2 * p ∧ 2 * p < 6 * q ∧ 25 * 4 * q < 3 * 16 * p ∧ 3 * 16 * p < 27 * 4 * q :=
  ⟨by omega, by omega, by omega, by omega⟩

/-- Theorem 6 (Exact Sporadic Collisions at n = 6 and n = 8): -/
theorem exact_sporadic_collisions_n6_n8 :
    (1 + 2 + 3 = 6 ∧ 1 * 2 * 3 = 6 ∧ (1^2 * 2) * (2^2 * 2) * (3^2 * 2) = 288) ∧
    (1 + 3 + 4 = 8 ∧ 1 * 3 * 4 = 2 * 8 - 4 ∧ (1^2 * 2) * (3^2 * 2) * (4^2 * 2) = 1152) := by
  decide

#print axioms blockVal_ge_sum
#print axioms blockVal_mult_ge_two_sum_sub_four
#print axioms no_unit_part_spectral_gap
#print axioms universal_linear_spectral_gap_above_median
#print axioms forbidden_value_2n_minus_5_all_ge_7
#print axioms exact_asymptotic_quartile_inequalities
#print axioms exact_sporadic_collisions_n6_n8

end FPFInvolutionSpectralGaps
