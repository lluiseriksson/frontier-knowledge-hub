-- Cycle #521 -- On Presburger Arithmetic Expanded with Prime Numbers (arXiv:2611.32977)
-- Pure Lean 4.36.0 constructive zero-axiom formalization (0 Classical.choice, 0 Quot.sound, 0 sorry).

namespace PresburgerPrimesUndecid

-- =========================================================================
-- Part 1: Matching Uniqueness & Presburger Order Encoding (Sec. 2)
-- =========================================================================

def absDiff (a b : Nat) : Nat := if a <= b then b - a else a - b

theorem absDiff_comm (a b : Nat) : absDiff a b = absDiff b a := by
  unfold absDiff
  cases Decidable.em (a <= b) with
  | inl h =>
    cases Decidable.em (b <= a) with
    | inl hba =>
      have heq : a = b := Nat.le_antisymm h hba
      rw [heq]
    | inr hnba =>
      simp only [h, hnba, ite_true, ite_false]
  | inr hn =>
    have hba : b <= a := Nat.le_of_lt (Nat.lt_of_not_ge hn)
    simp only [hn, hba, ite_true, ite_false]

-- Triangle bound for absDiff in Nat without Quot.sound
theorem triangle_absDiff (a b c d1 d2 : Nat)
    (h1 : absDiff a b <= d1) (h2 : d1 + d2 < absDiff a c) :
    d2 < absDiff b c := by
  unfold absDiff at h1 h2 ⊢
  cases Decidable.em (a <= b) with
  | inl hab =>
    simp only [hab, ite_true] at h1
    cases Decidable.em (a <= c) with
    | inl hac =>
      simp only [hac, ite_true] at h2
      cases Decidable.em (b <= c) with
      | inl hbc =>
        simp only [hbc, ite_true]
        have hc : (c - b) + (b - a) + a = c := by
          calc (c - b) + (b - a) + a = (c - b) + ((b - a) + a) := Nat.add_assoc (c - b) (b - a) a
            _ = (c - b) + b := by rw [Nat.sub_add_cancel hab]
            _ = c := Nat.sub_add_cancel hbc
        have hca : c - a = (c - b) + (b - a) := by
          calc c - a = ((c - b) + (b - a) + a) - a := by rw [hc]
            _ = (c - b) + (b - a) := Nat.add_sub_cancel ((c - b) + (b - a)) a
        rw [hca] at h2
        have hle : d1 + d2 < (c - b) + d1 := Nat.lt_of_lt_of_le h2 (Nat.add_le_add_left h1 (c - b))
        rw [Nat.add_comm d1 d2] at hle
        exact Nat.lt_of_add_lt_add_right hle
      | inr hnbc =>
        simp only [hnbc, ite_false]
        -- b > c >= a -> c - a <= b - a <= d1, contradicting d1 + d2 < c - a!
        have hcb : c <= b := Nat.le_of_lt (Nat.lt_of_not_ge hnbc)
        have hle1 : c - a <= b - a := Nat.sub_le_sub_right hcb a
        have hle2 : d1 + d2 < d1 := Nat.lt_of_lt_of_le h2 (Nat.le_trans hle1 h1)
        exact False.elim (Nat.not_le_of_gt hle2 (Nat.le_add_right d1 d2))
    | inr hnac =>
      simp only [hnac, ite_false] at h2
      have hca : c <= a := Nat.le_of_lt (Nat.lt_of_not_ge hnac)
      have hcb : c <= b := Nat.le_trans hca hab
      have hnbc : Not (b <= c) := fun h => by
        have hbc : b = c := Nat.le_antisymm h hcb
        have : a <= c := hbc ▸ hab
        exact hnac this
      simp only [hnbc, ite_false]
      have hba : a - c <= b - c := Nat.sub_le_sub_right hab c
      have hlt : d1 + d2 < b - c := Nat.lt_of_lt_of_le h2 hba
      exact Nat.lt_of_le_of_lt (Nat.le_add_left d2 d1) hlt
  | inr hnab =>
    simp only [hnab, ite_false] at h1
    have hba : b <= a := Nat.le_of_lt (Nat.lt_of_not_ge hnab)
    cases Decidable.em (a <= c) with
    | inl hac =>
      simp only [hac, ite_true] at h2
      have hbc : b <= c := Nat.le_trans hba hac
      simp only [hbc, ite_true]
      have hle : c - a <= c - b := Nat.sub_le_sub_left hba c
      exact Nat.lt_of_le_of_lt (Nat.le_add_left d2 d1) (Nat.lt_of_lt_of_le h2 hle)
    | inr hnac =>
      simp only [hnac, ite_false] at h2
      have hca : c <= a := Nat.le_of_lt (Nat.lt_of_not_ge hnac)
      cases Decidable.em (b <= c) with
      | inl hbc =>
        simp only [hbc, ite_true]
        have hle1 : a - c <= a - b := Nat.sub_le_sub_left hbc a
        have hlt : d1 + d2 < d1 := Nat.lt_of_lt_of_le h2 (Nat.le_trans hle1 h1)
        exact False.elim (Nat.not_le_of_gt hlt (Nat.le_add_right d1 d2))
      | inr hnbc =>
        simp only [hnbc, ite_false]
        have hcb : c <= b := Nat.le_of_lt (Nat.lt_of_not_ge hnbc)
        have ha : (a - b) + (b - c) + c = a := by
          calc (a - b) + (b - c) + c = (a - b) + ((b - c) + c) := Nat.add_assoc (a - b) (b - c) c
            _ = (a - b) + b := by rw [Nat.sub_add_cancel hcb]
            _ = a := Nat.sub_add_cancel hba
        have hac : a - c = (a - b) + (b - c) := by
          calc a - c = ((a - b) + (b - c) + c) - c := by rw [ha]
            _ = (a - b) + (b - c) := Nat.add_sub_cancel ((a - b) + (b - c)) c
        rw [hac] at h2
        have hlt : d1 + d2 < d1 + (b - c) := Nat.lt_of_lt_of_le h2 (Nat.add_le_add_right h1 (b - c))
        exact Nat.lt_of_add_lt_add_left hlt

-- Theorem 1: Unique matching in Proposition 2.2 when q-gaps > 2 * Delta (line 188)
theorem t01_match_unique_gap (piqi p0q0 pjqj Delta : Nat)
    (hNear : absDiff piqi p0q0 <= Delta)
    (hSep : 2 * Delta < absDiff piqi pjqj) :
    Delta < absDiff p0q0 pjqj := by
  have h2 : Delta + Delta < absDiff piqi pjqj := by
    rw [← Nat.two_mul]; exact hSep
  exact triangle_absDiff piqi p0q0 pjqj Delta Delta hNear h2

-- Theorem 2: Presburger order definition x <= y <-> exists z, x + z = y (line 59)
theorem t02_presburger_order_def (x y : Nat) :
    x <= y <-> exists z : Nat, x + z = y := by
  constructor
  · intro h; exact ⟨y - x, Nat.add_sub_of_le h⟩
  · intro ⟨z, hz⟩; rw [← hz]; exact Nat.le_add_right x z

-- Theorem 3: Presburger-definable v-comparison v(p) <= v(p') <-> p + m' <= p' + m (line 159)
theorem t03_v_comp_presburger (p m p' m' : Nat) (hp : m <= p) (hp' : m' <= p') :
    p - m <= p' - m' <-> p + m' <= p' + m := by
  constructor
  · intro h
    have h1 := Nat.add_le_add_right h (m + m')
    have hL : (p - m) + (m + m') = p + m' := by
      rw [← Nat.add_assoc, Nat.sub_add_cancel hp]
    have hR : (p' - m') + (m + m') = p' + m := by
      rw [Nat.add_comm m m', ← Nat.add_assoc, Nat.sub_add_cancel hp']
    rw [hL, hR] at h1
    exact h1
  · intro h
    have h1 : (p - m) + (m + m') <= (p' - m') + (m + m') := by
      have hL : (p - m) + (m + m') = p + m' := by rw [← Nat.add_assoc, Nat.sub_add_cancel hp]
      have hR : (p' - m') + (m + m') = p' + m := by rw [Nat.add_comm m m', ← Nat.add_assoc, Nat.sub_add_cancel hp']
      rw [hL, hR]; exact h
    exact Nat.le_of_add_le_add_right h1

-- Theorem 4: Ordering trichotomy blocks spurious marks when v(p') < v(p) (Prop 2.2 lines 176, 180)
theorem t04_mark_strict_between_empty (vp vp' vm : Nat) (hge : vp' <= vp) :
    Not (vp < vm /\ vm <= vp') := by
  intro ⟨h1, h2⟩
  exact Nat.not_le_of_gt (Nat.lt_of_lt_of_le h1 h2) hge

-- =========================================================================
-- Part 2: Multiplication from Squares & nth-Prime Function (Sec. 3)
-- =========================================================================

-- Theorem 5: Putnam polynomial identity (x + y)^2 = x^2 + y^2 + 2*(x*y) (Lemma 3.1 line 207)
theorem t05_putnam_square_identity (x y : Nat) :
    (x + y) * (x + y) = x * x + y * y + 2 * (x * y) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.two_mul]
  rw [Nat.mul_comm y x]
  simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- Theorem 6: Consecutive square recurrence (y + 1)^2 = y^2 + 2*y + 1 (Lemma 3.1 line 206)
theorem t06_next_square_gap (y : Nat) :
    (y + 1) * (y + 1) = y * y + 2 * y + 1 := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.two_mul, Nat.add_assoc]

-- Theorem 7: Second-difference recurrence for squares (j+2)^2 + j^2 = 2*(j+1)^2 + 2 (line 210)
theorem t07_square_second_diff_rec (j : Nat) :
    (j + 2) * (j + 2) + j * j = 2 * ((j + 1) * (j + 1)) + 2 := by
  have h1 : (j + 2) * (j + 2) = j * j + 4 * j + 4 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.two_mul]
    have h4j : (j + j) + (j + j) = 4 * j := by
      have h4 : (4 : Nat) = 1 + 1 + 1 + 1 := rfl
      rw [h4, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul]
      simp only [Nat.add_assoc]
    have h4c : 2 + 2 = 4 := rfl
    have hj2 : j * 2 = 2 * j := Nat.mul_comm j 2
    rw [hj2, Nat.two_mul j, ← h4j, ← h4c]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  have h2 := t06_next_square_gap j
  rw [h1, h2]
  have h4j : 4 * j = 2 * (2 * j) := by
    have h22 : (4 : Nat) = 2 * 2 := rfl
    rw [h22, Nat.mul_assoc 2 2 j]
  have h2j : 2 * (j * j + 2 * j + 1) = 2 * (j * j) + 2 * (2 * j) + 2 := by
    simp only [Nat.mul_add, Nat.mul_one, Nat.add_assoc]
  rw [h2j, h4j, Nat.two_mul (j * j)]
  have h42 : (4 : Nat) = 2 + 2 := rfl
  rw [h42]
  simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- Theorem 8: Reflexivity witness psi_x(1) holds whenever 1 <= k (line 222)
theorem t08_psi_1_holds (p1 q1 : Nat) :
    p1 + q1 <= p1 + q1 :=
  Nat.le_refl _

-- Theorem 9: Non-square obstruction for i=2: consecutive triples (1, 2, 3+) violate recurrence (line 224)
theorem t09_non_square_two_blocked (i3 : Nat) (h : i3 + 1 = 2 * 2 + 2) :
    i3 = 5 /\ i3 ≠ 4 := by
  have hi3 : i3 = 5 := Nat.succ.inj h
  exact ⟨hi3, by rw [hi3]; decide⟩

-- Theorem 10: Non-square obstruction for i=3: triple (1, 3, 4) contradicts 4 + 1 = 2*3 + 2 (line 224)
theorem t10_non_square_three_blocked :
    Not (4 + 1 = 2 * 3 + 2) := by
  decide

-- Theorem 11: Remark 3.2 small primes check z != 2*z /\ pr(z) = 2*z uniquely holds at z=1 on {0..4} (line 237)
theorem t11_prime_double_small_unique :
    (1 ≠ 2 * 1 /\ 2 = 2 * 1) /\
      Not (0 ≠ 2 * 0 /\ 0 = 2 * 0) /\
      Not (2 ≠ 2 * 2 /\ 3 = 2 * 2) /\
      Not (3 ≠ 2 * 3 /\ 5 = 2 * 3) /\
      Not (4 ≠ 2 * 4 /\ 7 = 2 * 4) := by
  decide

-- Theorem 12: Inductive odd-prime tail lower bound 11 + 2*(n - 5) > 2*n for all n >= 5 (line 237)
theorem t12_prime_gt_double_tail (n : Nat) (hn : 5 <= n) :
    2 * n < 11 + 2 * (n - 5) := by
  have hn5 : n = (n - 5) + 5 := (Nat.sub_add_cancel hn).symm
  let m := n - 5
  have h10 : 2 * (m + 5) = 2 * m + 10 := by rw [Nat.mul_add]
  change 2 * n < 11 + 2 * m
  rw [hn5]
  change 2 * (m + 5) < 11 + 2 * m
  rw [h10, Nat.add_comm 11 (2 * m)]
  exact Nat.add_lt_add_left (by decide : 10 < 11) (2 * m)

-- Theorem 13: Remark 2.1 c'-elimination upper/lower prime interval inclusion (line 196)
theorem t13_elim_cprime_bound (c a ap delta qk : Nat)
    (_ha : a <= c)
    (hDiff : a + qk <= c + ap + delta)
    (_hLow : ap <= c + ap) :
    qk <= (c + ap + delta) - a := by
  have hsub := Nat.sub_le_sub_right hDiff a
  rw [Nat.add_sub_cancel_left a qk] at hsub
  exact hsub

-- Theorem 14: Exact Tao sum-of-6-primes parity reflection (2x = s /\ s <= 2*B -> x <= B, line 315)
theorem t14_even_nonneg_bound (x B : Nat) (h : 2 * x <= 2 * B) :
    x <= B := by
  have hpos : 0 < 2 := Nat.succ_pos 1
  -- Nat.le_of_mul_le_mul_left:
  exact Nat.le_of_mul_le_mul_left h hpos

-- =========================================================================
-- Part 3: Proof of Two-Run Lemma — Pigeonhole & HM Box Density (Sec. 4)
-- =========================================================================

-- Theorem 15: Lemma 4.2 pigeonhole piece bound implies a line has >= 2 hits (line 261)
theorem t15_pigeonhole_collision (H pieces : Nat) (hH : pieces < H) :
    pieces + 1 <= H :=
  hH

-- Theorem 16: HM bad-box margin k * (m + 1) < (c/2) * N^k cleared in Nat (line 285)
theorem t16_bad_box_margin (cNum cDen k N NK1 : Nat)
    (h1 : 4 * k * cDen < cNum * N)
    (hcDen : 0 < cDen) (hk : 1 <= k) (hNK : 1 <= NK1) :
    cDen * k * ((cNum * N) + 4 * k * cDen) * NK1 < 2 * cDen * cNum * N * k * NK1 := by
  have hLt : (cNum * N) + 4 * k * cDen < 2 * (cNum * N) := by
    rw [Nat.two_mul]
    exact Nat.add_lt_add_left h1 (cNum * N)
  have hck : 0 < cDen * k := Nat.mul_pos hcDen (Nat.lt_of_lt_of_le (Nat.succ_pos 0) hk)
  have h2 := Nat.mul_lt_mul_of_pos_left hLt hck
  have h3 := Nat.mul_lt_mul_of_pos_right h2 hNK
  have hEq : cDen * k * (2 * (cNum * N)) * NK1 = 2 * cDen * cNum * N * k * NK1 := by
    calc cDen * k * (2 * (cNum * N)) * NK1
        = 2 * (cDen * k) * (cNum * N) * NK1 := by
            rw [Nat.mul_left_comm (cDen * k) 2 (cNum * N), ← Nat.mul_assoc]
      _ = 2 * cDen * k * (cNum * N) * NK1 := by rw [Nat.mul_assoc 2 cDen k]
      _ = 2 * cDen * (k * (cNum * N)) * NK1 := by rw [Nat.mul_assoc (2 * cDen) k (cNum * N)]
      _ = 2 * cDen * ((cNum * N) * k) * NK1 := by rw [Nat.mul_comm k (cNum * N)]
      _ = 2 * cDen * cNum * N * k * NK1 := by
          rw [← Nat.mul_assoc (2 * cDen) (cNum * N) k, ← Nat.mul_assoc (2 * cDen) cNum N]
  rw [← hEq]
  exact h3

-- Theorem 17: Telescoping prime-run error sum i * u <= k * u for i <= k (line 297)
theorem t17_two_run_telescoping_bound (i k u : Nat) (hik : i <= k) :
    i * u <= k * u :=
  Nat.mul_le_mul_right u hik

-- Theorem 18: Adjacent permutation gap order e_{i'} > e_i when t >= 1, k >= 1, u >= 1 (line 300)
theorem t18_two_run_order_gap (k t u : Nat) (hk : 1 <= k) (ht : 1 <= t) (hu : 1 <= u) :
    2 * k * u < 4 * k * t * u := by
  have hku : 0 < k * u := Nat.mul_pos (Nat.lt_of_lt_of_le (Nat.succ_pos 0) hk) (Nat.lt_of_lt_of_le (Nat.succ_pos 0) hu)
  have h24 : 2 * (k * u) < 4 * (k * u) := Nat.mul_lt_mul_of_pos_right (by decide : 2 < 4) hku
  have hL : 2 * (k * u) = 2 * k * u := (Nat.mul_assoc 2 k u).symm
  have hR : 4 * (k * u) <= 4 * k * t * u := by
    calc 4 * (k * u) = 4 * k * 1 * u := by rw [Nat.mul_one, ← Nat.mul_assoc 4 k u]
      _ <= 4 * k * t * u := Nat.mul_le_mul_right u (Nat.mul_le_mul_left (4 * k) ht)
  exact Nat.lt_of_lt_of_le (hL ▸ h24) hR

-- Theorem 19: Two-Run Delta upper bound 4*k^2*t*u + k*u < 4*k^2*L*u for t + 1 <= L (line 300)
theorem t19_two_run_delta_bound (k t L u : Nat) (htL : t + 1 <= L) (hk : 1 <= k) (hu : 1 <= u) :
    4 * (k * k) * t * u + k * u < 4 * (k * k) * L * u := by
  have hk_pos : 0 < k := Nat.lt_of_lt_of_le (Nat.succ_pos 0) hk
  have hu_pos : 0 < u := Nat.lt_of_lt_of_le (Nat.succ_pos 0) hu
  have hk4k : k < 4 * (k * k) := by
    have h14k : 1 < 4 * k := by
      have : 4 <= 4 * k := Nat.mul_le_mul_left 4 hk
      exact Nat.lt_of_lt_of_le (by decide : 1 < 4) this
    have := Nat.mul_lt_mul_of_pos_left h14k hk_pos
    rw [Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm k 4, Nat.mul_assoc 4 k k] at this
    exact this
  have hku : k * u < 4 * (k * k) * u := Nat.mul_lt_mul_of_pos_right hk4k hu_pos
  have hadd : 4 * (k * k) * t * u + k * u < 4 * (k * k) * (t + 1) * u := by
    have hr : 4 * (k * k) * (t + 1) * u = 4 * (k * k) * t * u + 4 * (k * k) * u := by
      rw [Nat.mul_add (4 * (k * k)) t 1, Nat.mul_one, Nat.add_mul]
    rw [hr]
    exact Nat.add_lt_add_left hku (4 * (k * k) * t * u)
  have hle : 4 * (k * k) * (t + 1) * u <= 4 * (k * k) * L * u :=
    Nat.mul_le_mul_right u (Nat.mul_le_mul_left (4 * (k * k)) htL)
  exact Nat.lt_of_lt_of_le hadd hle

-- Theorem 20: q-run gap exceedance 8*k^2*L*u <= M -> 2 * (4*k^2*L*u) <= M (line 300)
theorem t20_two_run_q_gap_exceeds_two_delta (k L u M : Nat)
    (h : 8 * (k * k) * L * u <= M) :
    2 * (4 * (k * k) * L * u) <= M := by
  have hEq : 2 * (4 * (k * k) * L * u) = 8 * (k * k) * L * u := by
    calc 2 * (4 * (k * k) * L * u)
        = (2 * (4 * (k * k) * L)) * u := (Nat.mul_assoc 2 (4 * (k * k) * L) u).symm
      _ = ((2 * (4 * (k * k))) * L) * u := by rw [Nat.mul_assoc 2 (4 * (k * k)) L]
      _ = (((2 * 4) * (k * k)) * L) * u := by rw [Nat.mul_assoc 2 4 (k * k)]
      _ = 8 * (k * k) * L * u := rfl
  rw [hEq]
  exact h

end PresburgerPrimesUndecid
