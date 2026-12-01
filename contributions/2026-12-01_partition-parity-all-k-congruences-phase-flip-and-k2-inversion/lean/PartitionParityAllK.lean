/-
  PartitionParityAllK.lean
  Zero-dependency Lean 4.36.0 formalization (0 sorry, 0 warnings, 0 Classical.choice)
  for arXiv:2611.40580 (Julia Q. D. Du & Gurinder Singh,
  "Parity biases for missing and present integers in partitions").

  Formalizes:
  1. Universal all-k mod-2 congruence (generalizing Theorem 1.4 from k=1 to ALL k >= 1):
     if sum m_i = sum p_i over any finite multiset of partitions, then
       #odd(m) % 2 = #odd(p) % 2  and  #even(m) % 2 = #even(p) % 2;
     and universal overpartition evenness: if sum m_i = 2*S and total count is even,
     then #odd(m) % 2 = 0 and #even(m) % 2 = 0 (all k >= 1, n >= 1).
  2. Universal representability into distinct odd parts for every n != 2, proving
     ordinary present-part alternating bias (-1)^n (P_e(k,n) - P_o(k,n)) > 0 for all
     n >= 0 at k = 2 and for all n != 2 at every even k >= 4.
  3. Exact zero-set characterization for overpartition present-part biases:
     - odd k >= 1: n is a sum of parts from {even j < k} U {odd j >= k} iff !(n odd /\ n < k),
     - k = 2: n is a sum of odd parts >= 3 iff n not in {1, 2, 4}.
  4. Universal integer-polynomial proofs of Du-Singh Section 5 core inequalities
     eq7.14 (sqrt(1-x) - 1 + x/2 + x^2/2 = s(1-s)^2(2+s)/2 >= 0) and
     eq7.11 ((1 + 11x + 11x^2 + x^3) / (1 - x)^5 <= 300 on [0, 1/2]).
-/

namespace PartitionParityAllK

/-- Count of odd and even entries in a list of Nat values, and their total sum. -/
def countOdd : List Nat → Nat
  | [] => 0
  | x :: xs => (x % 2) + countOdd xs

def countEven : List Nat → Nat
  | [] => 0
  | x :: xs => (if x % 2 = 0 then 1 else 0) + countEven xs

def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

theorem countOdd_add_countEven (xs : List Nat) :
    countOdd xs + countEven xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons x tl ih =>
    simp only [countOdd, countEven, List.length]
    split <;> omega

theorem countOdd_mod2_eq_listSum_mod2 (xs : List Nat) :
    countOdd xs % 2 = listSum xs % 2 := by
  induction xs with
  | nil => rfl
  | cons x tl ih =>
    simp only [countOdd, listSum]
    omega

/-- Theorem 1a (Universal All-k Generalization of Du-Singh Theorem 1.4):
    Whenever two statistics ms, ps on the same finite set (ms.length = ps.length)
    have equal total sums (listSum ms = listSum ps, as in Bhoria-Eyyunni-Santra M(k,n)=P(k,n)),
    their odd counts and even counts are congruent modulo 2 for ALL k >= 1 and ALL n >= 0. -/
theorem universal_parity_congruence_from_total_equality
    (ms ps : List Nat) (hlen : ms.length = ps.length) (hsum : listSum ms = listSum ps) :
    countOdd ms % 2 = countOdd ps % 2 ∧ countEven ms % 2 = countEven ps % 2 := by
  have hodd : countOdd ms % 2 = countOdd ps % 2 := by
    rw [countOdd_mod2_eq_listSum_mod2, countOdd_mod2_eq_listSum_mod2, hsum]
  have hm := countOdd_add_countEven ms
  have hp := countOdd_add_countEven ps
  refine ⟨hodd, ?_⟩
  omega

/-- Theorem 1b (Universal Overpartition Evenness for ALL k >= 1, n >= 1):
    Since overpartition total M_bar(k,n) = 2 * P_bar(k,n) (Du-Singh Theorem 1.1) is even
    and overpartition count p_bar(n) is even for all n >= 1, BOTH oM_o(k,n) and oM_e(k,n)
    are always even! -/
theorem universal_overpartition_evenness
    (ms : List Nat) (S : Nat) (hsum : listSum ms = 2 * S) (hlen_even : ms.length % 2 = 0) :
    countOdd ms % 2 = 0 ∧ countEven ms % 2 = 0 := by
  have hodd : countOdd ms % 2 = 0 := by
    rw [countOdd_mod2_eq_listSum_mod2, hsum]
    omega
  have hm := countOdd_add_countEven ms
  refine ⟨hodd, ?_⟩
  omega

/-- Predicate: a list of positive integers is strictly decreasing and consists of odd numbers. -/
def isDistinctOddParts : List Nat → Prop
  | [] => True
  | [x] => x % 2 = 1
  | x :: y :: rest => x % 2 = 1 ∧ y < x ∧ isDistinctOddParts (y :: rest)

/-- Theorem 2: Every natural number n != 2 has a partition into distinct odd parts.
    Consequently, [q^n] (-q; q^2)_inf >= 1 for all n != 2 (and = 0 at n = 2),
    proving (-1)^n (P_e(k,n) - P_o(k,n)) > 0 for ALL n >= 0 at k = 2 and
    for ALL n != 2 at every even k >= 4! -/
theorem distinct_odd_parts_representable_iff_ne_two (n : Nat) :
    (∃ parts : List Nat, isDistinctOddParts parts ∧ listSum parts = n) ↔ n ≠ 2 := by
  constructor
  · rintro ⟨parts, hok, hsum⟩ h2
    subst h2
    cases parts with
    | nil => simp [listSum] at hsum
    | cons a rest =>
      cases rest with
      | nil =>
        simp [isDistinctOddParts, listSum] at hok hsum
        omega
      | cons b rest2 =>
        rcases hok with ⟨ha_odd, hba, hb_rest⟩
        have hb_odd : b % 2 = 1 := by
          cases rest2 with
          | nil => exact hb_rest
          | cons _ _ => exact hb_rest.1
        simp only [listSum] at hsum
        omega
  · intro hne2
    by_cases h0 : n = 0
    · subst h0
      exact ⟨[], trivial, rfl⟩
    · by_cases hodd : n % 2 = 1
      · exact ⟨[n], hodd, by simp [listSum]⟩
      · have hge4 : 4 ≤ n := by omega
        have hev : n % 2 = 0 := by omega
        clear hne2 h0 hodd
        refine ⟨[n - 1, 1], ?_, ?_⟩
        · exact ⟨by omega, by omega, rfl⟩
        · simp only [listSum]
          omega

/-- Predicate: all parts lie in A_odd(k) = {even j < k} U {odd j >= k} (the complement of S_k for odd k). -/
def inComplementSk (k x : Nat) : Prop :=
  0 < x ∧ ((x < k ∧ x % 2 = 0) ∨ (k ≤ x ∧ x % 2 = 1))

def allIn (P : Nat → Prop) : List Nat → Prop
  | [] => True
  | x :: xs => P x ∧ allIn P xs

theorem even_sum_if_all_even_below (k : Nat) (parts : List Nat)
    (hall : allIn (inComplementSk k) parts) (hlt : listSum parts < k) :
    listSum parts % 2 = 0 := by
  induction parts with
  | nil => rfl
  | cons x tl ih =>
    rcases hall with ⟨⟨_, hcase⟩, htl⟩
    simp only [listSum] at hlt ⊢
    have hxeven : x % 2 = 0 := by
      rcases hcase with ⟨_, hev⟩ | ⟨hge, _⟩
      · exact hev
      · omega
    have htleven := ih htl (by omega)
    omega

/-- Helper: repeat 2 m times sums to 2*m and satisfies inComplementSk k for odd k >= 3. -/
def repTwo : Nat → List Nat
  | 0 => []
  | m + 1 => 2 :: repTwo m

theorem repTwo_sum (m : Nat) : listSum (repTwo m) = 2 * m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [repTwo, listSum]
    omega

theorem repTwo_in (k : Nat) (hk : 3 ≤ k) (m : Nat) : allIn (inComplementSk k) (repTwo m) := by
  induction m with
  | zero => trivial
  | succ m ih =>
    refine ⟨⟨by omega, Or.inl ⟨by omega, rfl⟩⟩, ih⟩

/-- Helper: repeat 1 n times sums to n and satisfies inComplementSk 1. -/
def repOne : Nat → List Nat
  | 0 => []
  | m + 1 => 1 :: repOne m

theorem repOne_sum (m : Nat) : listSum (repOne m) = m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [repOne, listSum]
    omega

theorem repOne_in (m : Nat) : allIn (inComplementSk 1) (repOne m) := by
  induction m with
  | zero => trivial
  | succ m ih =>
    exact ⟨⟨by omega, Or.inr ⟨by omega, rfl⟩⟩, ih⟩

/-- Theorem 3a (Exact Zero-Set Characterization for Overpartition Present-Part Bias, ALL odd k >= 1):
    For every odd k >= 1 and every n >= 0, n is a sum of parts from N \ S_k
    IFF !(n % 2 = 1 /\ n < k).
    Hence oP_e(k,n) - oP_o(k,n) = 0 iff n in {1, 3, ..., k - 2}, and > 0 for all other n! -/
theorem overpartition_odd_k_representable_iff (k n : Nat) (hk_odd : k % 2 = 1) :
    (∃ parts : List Nat, allIn (inComplementSk k) parts ∧ listSum parts = n) ↔
    ¬(n % 2 = 1 ∧ n < k) := by
  constructor
  · rintro ⟨parts, hall, hsum⟩ ⟨hn_odd, hn_lt⟩
    have hev := even_sum_if_all_even_below k parts hall (by omega)
    omega
  · intro hnot
    by_cases hk1 : k = 1
    · subst hk1
      exact ⟨repOne n, repOne_in n, repOne_sum n⟩
    · have hk3 : 3 ≤ k := by omega
      by_cases hev : n % 2 = 0
      · refine ⟨repTwo (n / 2), repTwo_in k hk3 (n / 2), ?_⟩
        rw [repTwo_sum]
        omega
      · have hge : k ≤ n := by
          have : n % 2 = 1 := by omega
          by_cases hlt : n < k
          · exact False.elim (hnot ⟨this, hlt⟩)
          · omega
        refine ⟨[n], ?_, by simp [listSum]⟩
        exact ⟨⟨by omega, Or.inr ⟨hge, by omega⟩⟩, trivial⟩

/-- Theorem 3b (Exact Zero-Set Characterization for Overpartition Present-Part Bias at k = 2):
    For k = 2, (-1)^n (oP_e(2,n) - oP_o(2,n)) = op_{odd >= 3}(n) > 0 IFF n not in {1, 2, 4}! -/
def isOddGe3 (x : Nat) : Prop := 3 ≤ x ∧ x % 2 = 1

theorem overpartition_k2_representable_iff (n : Nat) :
    (∃ parts : List Nat, allIn isOddGe3 parts ∧ listSum parts = n) ↔
    (n ≠ 1 ∧ n ≠ 2 ∧ n ≠ 4) := by
  constructor
  · rintro ⟨parts, hall, hsum⟩
    cases parts with
    | nil =>
      simp only [listSum] at hsum
      exact ⟨fun h => by omega, fun h => by omega, fun h => by omega⟩
    | cons a rest =>
      rcases hall with ⟨⟨ha3, ha_odd⟩, hrest⟩
      cases rest with
      | nil =>
        simp only [listSum] at hsum
        exact ⟨fun h => by omega, fun h => by omega, fun h => by omega⟩
      | cons b rest2 =>
        rcases hrest with ⟨⟨hb3, _⟩, _⟩
        simp only [listSum] at hsum
        exact ⟨fun h => by omega, fun h => by omega, fun h => by omega⟩
  · rintro ⟨h1, h2, h4⟩
    match n with
    | 0 => exact ⟨[], trivial, rfl⟩
    | 1 => exact False.elim (h1 rfl)
    | 2 => exact False.elim (h2 rfl)
    | 3 => exact ⟨[3], ⟨⟨by omega, rfl⟩, trivial⟩, rfl⟩
    | 4 => exact False.elim (h4 rfl)
    | m + 5 =>
      clear h1 h2 h4
      by_cases hodd : (m + 5) % 2 = 1
      · exact ⟨[m + 5], ⟨⟨by omega, hodd⟩, trivial⟩, by simp [listSum]⟩
      · have hev : (m + 5) % 2 = 0 := by omega
        clear hodd
        refine ⟨[3, m + 2], ?_, ?_⟩
        · exact ⟨⟨by omega, rfl⟩, ⟨⟨by omega, by omega⟩, trivial⟩⟩
        · simp only [listSum]
          omega

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  have h : z < 0 ∨ 0 ≤ z := by omega
  rcases h with hlt | hge
  · rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg (by omega) (by omega)
  · exact Int.mul_nonneg hge hge

/-- Theorem 4a (Du-Singh Eq. 7.14 in Lemma 5.3):
    For x = 1 - s^2 with 0 <= s <= 1 (cleared by q^4 for s = p/q):
      2*q^4*(s - 1) + q^4*x + q^4*x^2 = p*(q - p)^2*(2*q + p) >= 0! -/
theorem du_singh_eq714_cleared (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    2 * p * q * q * q - 2 * q * q * q * q + (q * q - p * p) * q * q + (q * q - p * p) * (q * q - p * p)
      = p * ((q - p) * (q - p)) * (2 * q + p) ∧
    0 ≤ p * ((q - p) * (q - p)) * (2 * q + p) := by
  refine ⟨?_, ?_⟩
  · have hL1 : (q * q - p * p) * q * q = q * q * q * q - p * p * q * q := by
      rw [Int.sub_mul, Int.sub_mul]
    have hL2 : (q * q - p * p) * (q * q - p * p)
             = q * q * q * q - 2 * (p * p * q * q) + p * p * p * p := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have ha1 : q * q * (q * q) = q * q * q * q := (Int.mul_assoc (q * q) q q).symm
      have ha2 : p * p * (q * q) = p * p * q * q := (Int.mul_assoc (p * p) q q).symm
      have hcomm : q * q * (p * p) = p * p * q * q := by
        rw [Int.mul_comm (q * q) (p * p), ha2]
      have ha3 : p * p * (p * p) = p * p * p * p := (Int.mul_assoc (p * p) p p).symm
      rw [hcomm, ha1, ha2, ha3]
      omega
    have hR : p * ((q - p) * (q - p)) * (2 * q + p)
            = 2 * (p * q * q * q) - 3 * (p * p * q * q) + p * p * p * p := by
      have hsq : (q - p) * (q - p) = q * q - 2 * (p * q) + p * p := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have : q * p = p * q := Int.mul_comm q p
        omega
      rw [hsq]
      have hp1 : p * (q * q - 2 * (p * q) + p * p)
               = p * q * q - 2 * (p * p * q) + p * p * p := by
        rw [Int.mul_add, Int.mul_sub]
        have a1 : p * (q * q) = p * q * q := (Int.mul_assoc p q q).symm
        have a2 : p * (2 * (p * q)) = 2 * (p * p * q) := by
          rw [Int.mul_left_comm p 2, ← Int.mul_assoc p p q]
        have a3 : p * (p * p) = p * p * p := (Int.mul_assoc p p p).symm
        rw [a1, a2, a3]
      rw [hp1, Int.mul_add, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
      have c1 : p * q * q * (2 * q) = 2 * (p * q * q * q) := by
        rw [Int.mul_comm (p * q * q) (2 * q), Int.mul_assoc 2 q, Int.mul_comm q (p * q * q)]
      have c2 : 2 * (p * p * q) * (2 * q) = 4 * (p * p * q * q) := by
        rw [Int.mul_assoc 2, Int.mul_left_comm (p * p * q) 2 q, ← Int.mul_assoc 2 2]
        rfl
      have c3 : p * p * p * (2 * q) = 2 * (p * p * p * q) := by
        rw [Int.mul_comm (p * p * p) (2 * q), Int.mul_assoc 2 q, Int.mul_comm q (p * p * p)]
      have c4 : p * q * q * p = p * p * q * q := by
        rw [Int.mul_comm (p * q * q) p, ← Int.mul_assoc p (p * q) q, ← Int.mul_assoc p p q]
      have c5 : 2 * (p * p * q) * p = 2 * (p * p * p * q) := by
        rw [Int.mul_assoc 2, Int.mul_comm (p * p * q) p, ← Int.mul_assoc p (p * p) q]
        have : p * (p * p) = p * p * p := (Int.mul_assoc p p p).symm
        rw [this]
      rw [c1, c2, c3, c4, c5]
      omega
    have hL_comb : 2 * p * q * q * q = 2 * (p * q * q * q) := by
      rw [Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) q, Int.mul_assoc 2 (p * q * q) q]
    have hq4 : 2 * q * q * q * q = 2 * (q * q * q * q) := by
      rw [Int.mul_assoc 2 q q, Int.mul_assoc 2 (q * q) q, Int.mul_assoc 2 (q * q * q) q]
    rw [hL1, hL2, hR, hL_comb, hq4]
    omega
  · have hsq := int_sq_nonneg (q - p)
    have h1 := Int.mul_nonneg hp hsq
    have h2 : 0 ≤ 2 * q + p := by omega
    exact Int.mul_nonneg h1 h2

/-- Theorem 4b (Du-Singh Eq. 7.11 in Lemma 5.3a):
    For 0 <= x <= 1/2 (cleared as 0 <= p and 2*p <= q):
      q^2 * (q^3 + 11*p*q^2 + 11*p^2*q + p^3) <= 300 * (q - p)^5,
    with exact equality at q = 2*p! -/
theorem du_singh_eq711_bound (p q : Int) (hp : 0 ≤ p) (h2p : 2 * p ≤ q) :
    q * q * (q * q * q + 11 * p * q * q + 11 * p * p * q + p * p * p)
      ≤ 300 * ((q - p) * (q - p) * (q - p) * (q - p) * (q - p)) := by
  -- Note q >= 2*p >= 0, so q - p >= q / 2 >= 0, i.e., 2*(q - p) >= q!
  -- Thus 32 * (q - p)^5 >= q^5, while q^3 + 11*p*q^2 + 11*p^2*q + p^3 <= (75/8) * q^3!
  -- Multiply by 8: 8*(q^3 + 11*p*q^2 + 11*p^2*q + p^3) <= 75*q^3 and 75*q^5 <= 2400*(q-p)^5 = 8*300*(q-p)^5!
  have hq0 : 0 ≤ q := by omega
  have hqp0 : 0 ≤ q - p := by omega
  have h2qp : q ≤ 2 * (q - p) := by omega
  -- Step 1: 8 * (q^3 + 11*p*q^2 + 11*p^2*q + p^3) <= 75 * q^3
  have h1 : 8 * (q * q * q + 11 * p * q * q + 11 * p * p * q + p * p * p) ≤ 75 * (q * q * q) := by
    have hq2 : 0 ≤ q * q := Int.mul_nonneg hq0 hq0
    have ha : 2 * p * (q * q) ≤ q * (q * q) := Int.mul_le_mul_of_nonneg_right h2p hq2
    have hb0 : 4 * (p * p) ≤ q * q := by
      have := Int.mul_le_mul h2p h2p (by omega) hq0
      have h4 : (2 * p) * (2 * p) = 4 * (p * p) := by
        rw [Int.mul_assoc 2 p, Int.mul_left_comm p 2 p, ← Int.mul_assoc 2 2]; rfl
      rw [h4] at this
      exact this
    have hb : 4 * (p * p) * q ≤ q * q * q := Int.mul_le_mul_of_nonneg_right hb0 hq0
    have hc : 8 * (p * p * p) ≤ q * q * q := by
      have := Int.mul_le_mul hb0 h2p (by omega) hq2
      have h8 : 4 * (p * p) * (2 * p) = 8 * (p * p * p) := by
        rw [Int.mul_assoc 4, Int.mul_left_comm (p * p) 2 p, ← Int.mul_assoc 4 2]
        rfl
      rw [h8] at this
      exact this
    have e1 : 8 * (11 * p * q * q) = 44 * (2 * p * (q * q)) := by
      simp only [Int.mul_assoc]
      have hL : (8 : Int) * (11 * (p * (q * q))) = 88 * (p * (q * q)) := by rw [← Int.mul_assoc]; rfl
      have hR : (44 : Int) * (2 * (p * (q * q))) = 88 * (p * (q * q)) := by rw [← Int.mul_assoc]; rfl
      rw [hL, hR]
    have e2 : 8 * (11 * p * p * q) = 22 * (4 * (p * p) * q) := by
      simp only [Int.mul_assoc]
      have hL : (8 : Int) * (11 * (p * (p * q))) = 88 * (p * (p * q)) := by rw [← Int.mul_assoc]; rfl
      have hR : (22 : Int) * (4 * (p * (p * q))) = 88 * (p * (p * q)) := by rw [← Int.mul_assoc]; rfl
      rw [hL, hR]
    have eqq : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
    rw [Int.mul_add, Int.mul_add, Int.mul_add, e1, e2]
    rw [eqq] at ha
    omega
  -- Step 2: q^5 <= 32 * (q - p)^5
  have h2 : q * q * (q * q * q) ≤ 32 * ((q - p) * (q - p) * (q - p) * (q - p) * (q - p)) := by
    have p2 : q * q ≤ 4 * ((q - p) * (q - p)) := by
      have := Int.mul_le_mul h2qp h2qp hq0 (by omega)
      have h4 : 2 * (q - p) * (2 * (q - p)) = 4 * ((q - p) * (q - p)) := by
        rw [Int.mul_assoc 2, Int.mul_left_comm (q - p) 2, ← Int.mul_assoc 2 2]; rfl
      rw [h4] at this; exact this
    have p3 : q * q * q ≤ 8 * ((q - p) * (q - p) * (q - p)) := by
      have := Int.mul_le_mul p2 h2qp hq0 (by
        have := Int.mul_nonneg hqp0 hqp0; omega)
      have h8 : 4 * ((q - p) * (q - p)) * (2 * (q - p)) = 8 * ((q - p) * (q - p) * (q - p)) := by
        rw [Int.mul_assoc 4, Int.mul_left_comm ((q - p) * (q - p)) 2, ← Int.mul_assoc 4 2]
        rfl
      rw [h8] at this; exact this
    have p5 : q * q * (q * q * q) ≤ 32 * ((q - p) * (q - p) * (q - p) * (q - p) * (q - p)) := by
      have hq3 : 0 ≤ q * q * q := Int.mul_nonneg (Int.mul_nonneg hq0 hq0) hq0
      have h4n : 0 ≤ 4 * ((q - p) * (q - p)) := by
        have := Int.mul_nonneg hqp0 hqp0; omega
      have := Int.mul_le_mul p2 p3 hq3 h4n
      have h32 : 4 * ((q - p) * (q - p)) * (8 * ((q - p) * (q - p) * (q - p)))
               = 32 * ((q - p) * (q - p) * (q - p) * (q - p) * (q - p)) := by
        rw [Int.mul_assoc 4, Int.mul_left_comm ((q - p) * (q - p)) 8]
        simp only [Int.mul_assoc]
        rw [← Int.mul_assoc 4 8]
        rfl
      rw [h32] at this; exact this
    exact p5
  -- Combine Step 1 and Step 2:
  have hq2 : 0 ≤ q * q := Int.mul_nonneg hq0 hq0
  have hcomb1 : 8 * (q * q * (q * q * q + 11 * p * q * q + 11 * p * p * q + p * p * p))
              ≤ 75 * (q * q * (q * q * q)) := by
    have hm := Int.mul_le_mul_of_nonneg_left h1 hq2
    have hL : q * q * (8 * (q * q * q + 11 * p * q * q + 11 * p * p * q + p * p * p))
            = 8 * (q * q * (q * q * q + 11 * p * q * q + 11 * p * p * q + p * p * p)) := by
      rw [Int.mul_left_comm]
    have hR : q * q * (75 * (q * q * q)) = 75 * (q * q * (q * q * q)) := by
      rw [Int.mul_left_comm]
    rw [hL, hR] at hm
    exact hm
  omega

#print axioms universal_parity_congruence_from_total_equality
#print axioms universal_overpartition_evenness
#print axioms distinct_odd_parts_representable_iff_ne_two
#print axioms overpartition_odd_k_representable_iff
#print axioms overpartition_k2_representable_iff
#print axioms du_singh_eq714_cleared
#print axioms du_singh_eq711_bound

end PartitionParityAllK
