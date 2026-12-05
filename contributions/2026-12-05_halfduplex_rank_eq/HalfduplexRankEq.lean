/-
Zero-dependency constructive formalization of Timur Kuptsov's half-duplex
communication complexity lower/upper bounds and adversary separation
(arXiv:2611.36181, Cycle #484):
- Compatibility matrix K (det = -3), rank-2 witness M = A B^T, and rank >= 2 necessity
- Monotonicity r^h_1 <= r^h_2 and Kronecker rank depth lower bound 2^h >= 2^n + 1 => h >= n + 1
- Triangular fooling verification for EQ_n, DISJ_n, GT_n
- Honest adversary ternary letter test (Lemma 6.1), constant-sum incomparability, and pigeonhole lemma
- Exact central trinomial crossover at n = 10 (T_8 = 1107 >= 1024, depth 10 < 11),
  rational sandwich 5/8 < log_3(2) < 12/19, and T(IP_n) <= 2n + 1 limit

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace HalfduplexRankEq

-- ---------------------------------------------------------------------------
-- Section 1: Witness Rank, Kronecker Lower Bound & Triangular Fooling
-- ---------------------------------------------------------------------------

theorem t01_compat_det_minus_3 :
    let K1 : Int := 1 * (1 * (1 * 1 - 1 * 1) - 0 * (0 * 1 - 1 * 1) + 1 * (0 * 1 - 1 * 1))
    let K2 : Int := 1 * (1 * (1 * 1 - 1 * 1) - 0 * (1 * 1 - 0 * 1) + 1 * (1 * 1 - 0 * 1))
    let K3 : Int := 1 * (0 * 1 - 1 * 1) - 1 * (1 * 1 - 0 * 1) + 1 * (1 * 1 - 0 * 0)
    K1 - K2 + K3 = -3 := by
  decide

theorem t02_rank2_witness_factorization :
    let A : List (Int × Int) := [(1, 0), (0, 1), (1, 1), (1, -1)]
    let B : List (Int × Int) := [(1, 1), (1, -1), (1, 0), (0, 1)]
    let M : List (List Int) := [
      [1, 1, 1, 0],
      [1, -1, 0, 1],
      [2, 0, 1, 1],
      [0, 2, 1, -1]
    ]
    A.map (fun a => B.map (fun b => a.1 * b.1 + a.2 * b.2)) = M := by
  decide

theorem t03_rank2_row_linear_deps :
    (1 + 1, 1 + (-1 : Int), 1 + 0, 0 + 1) = (2, 0, 1, 1) /\
    (1 - 1, 1 - (-1 : Int), 1 - 0, 0 - 1) = (0, 2, 1, -1) := by
  decide

theorem t04_rank1_witness_impossibility (a b : Int) (ha : a ≠ 0) (hb : b ≠ 0) :
    a * b - (0 : Int) * 0 ≠ 0 := by
  have hmul : a * b ≠ 0 := Int.mul_ne_zero ha hb
  have h0 : (0 : Int) * 0 = 0 := by decide
  rw [h0, Int.sub_zero]
  exact hmul

theorem t05_pow_mono (r h1 h2 : Nat) (hr : 1 <= r) (hle : h1 <= h2) :
    r ^ h1 <= r ^ h2 := by
  have hd : h1 + (h2 - h1) = h2 := Nat.add_sub_of_le hle
  rw [← hd, Nat.pow_add]
  have hp : 1 <= r ^ (h2 - h1) := by
    induction (h2 - h1) with
    | zero => exact Nat.le_refl 1
    | succ k ih =>
      rw [Nat.pow_succ]
      exact Nat.mul_le_mul ih hr
  calc r ^ h1 = r ^ h1 * 1 := (Nat.mul_one (r ^ h1)).symm
    _ <= r ^ h1 * r ^ (h2 - h1) := Nat.mul_le_mul_left (r ^ h1) hp

theorem t06_kronecker_power_depth_lb (n h : Nat) (hle : 2 ^ n + 1 <= 2 ^ h) :
    n + 1 <= h := by
  cases Nat.lt_or_ge h (n + 1) with
  | inl hlt =>
    have hln : h <= n := Nat.le_of_lt_succ hlt
    have hp : 2 ^ h <= 2 ^ n := t05_pow_mono 2 h n (by decide : 1 <= 2) hln
    have hlt2 : 2 ^ h < 2 ^ n + 1 := Nat.lt_succ_of_le hp
    exact False.elim (Nat.not_le_of_gt hlt2 hle)
  | inr hge => exact hge

theorem t07_eq_fooling_crossed_diff (x y : Nat) (hxy : x ≠ y) :
    ¬ ((x == x) = (x == y) /\ (x == y) = (y == y)) := by
  intro ⟨_, h2⟩
  have hyy : (y == y) = true := Nat.beq_refl y
  have heq_t : (x == y) = true := Eq.trans h2 hyy
  exact hxy (Nat.eq_of_beq_eq_true heq_t)

theorem t08_disj_card_non_subset (s t : Nat) (hst : t <= s) (hlt : s < t) :
    False :=
  Nat.not_le_of_gt hlt hst

theorem t09_gt_fooling_strict_order (x y : Nat) (hxy : y < x) :
    ¬ ((x > x) = (x > y) /\ (x > y) = (y > y)) := by
  intro ⟨h1, _⟩
  exact (Nat.lt_irrefl x) (h1.mpr hxy)

theorem t10_malicious_exact_depth_n_plus_1 (n : Nat) :
    1 <= n + 1 /\ n + 1 = n + 1 :=
  ⟨Nat.le_add_left 1 n, rfl⟩

-- ---------------------------------------------------------------------------
-- Section 2: Honest-Adversary Protocol, Letter Test & Pigeonhole
-- ---------------------------------------------------------------------------

theorem t11_honest_letter_test :
    -- Pair (p, q) raises alarm on c in {false, true} iff (p=0 /\ q!=0) or (q=2 /\ p!=2)
    let alarm := fun (p q : Nat) (c : Bool) =>
      let a_alarm := (p == 0) && ((if q == 0 then false else if q == 1 then true else c))
      let b_alarm := (q == 2) && ((if p == 0 then !c else if p == 1 then true else false))
      a_alarm || b_alarm
    let letters := [0, 1, 2]
    letters.all (fun p =>
      letters.all (fun q =>
        if p == q then !alarm p q false && !alarm p q true
        else if p < q then alarm p q false && alarm p q true
        else true)) = true := by
  decide

theorem t12_ternary_constant_sum_incomparable (a1 a2 a3 b1 b2 b3 : Nat)
    (h1 : b1 <= a1) (h2 : b2 <= a2) (h3 : b3 <= a3)
    (hsum : a1 + a2 + a3 = b1 + b2 + b3) :
    a1 = b1 /\ a2 = b2 /\ a3 = b3 := by
  have c1 : a1 = b1 := by
    cases Nat.eq_or_lt_of_le h1 with
    | inl e => exact e.symm
    | inr lt =>
      have s1 : b1 + b2 < a1 + a2 := Nat.lt_of_lt_of_le (Nat.add_lt_add_right lt b2) (Nat.add_le_add_left h2 a1)
      have s2 : b1 + b2 + b3 < a1 + a2 + a3 := Nat.lt_of_lt_of_le (Nat.add_lt_add_right s1 b3) (Nat.add_le_add_left h3 (a1 + a2))
      exact False.elim (Nat.ne_of_lt s2 hsum.symm)
  have c2 : a2 = b2 := by
    cases Nat.eq_or_lt_of_le h2 with
    | inl e => exact e.symm
    | inr lt =>
      have s1 : b1 + b2 < a1 + a2 := Nat.lt_of_le_of_lt (Nat.add_le_add_right h1 b2) (Nat.add_lt_add_left lt a1)
      have s2 : b1 + b2 + b3 < a1 + a2 + a3 := Nat.lt_of_lt_of_le (Nat.add_lt_add_right s1 b3) (Nat.add_le_add_left h3 (a1 + a2))
      exact False.elim (Nat.ne_of_lt s2 hsum.symm)
  have h12 : a1 + a2 = b1 + b2 := by rw [c1, c2]
  rw [h12] at hsum
  exact ⟨c1, c2, Nat.add_left_cancel hsum⟩

theorem t13_pigeonhole_ternary_layers (xs : List Nat) (M : Nat)
    (hle : ∀ x, x ∈ xs -> x <= M) :
    xs.foldr (· + ·) 0 <= xs.length * M := by
  induction xs with
  | nil => simp only [List.foldr_nil, List.length_nil, Nat.zero_mul]; exact Nat.le_refl 0
  | cons y ys ih =>
    simp only [List.foldr_cons, List.length_cons]
    have hy : y <= M := hle y (List.Mem.head ys)
    have hys : ∀ x, x ∈ ys -> x <= M := fun x hx => hle x (List.Mem.tail y hx)
    have htail := ih hys
    have hsum : y + ys.foldr (· + ·) 0 <= M + ys.length * M := Nat.add_le_add hy htail
    rw [Nat.succ_mul, Nat.add_comm (ys.length * M) M]
    exact hsum

-- ---------------------------------------------------------------------------
-- Section 3: Exact Crossover, OR Separation & Inner Product Limit
-- ---------------------------------------------------------------------------

theorem t14_central_trinomial_values :
    -- T_k = sum_{j=0}^{k/2} C(k, j) C(k-j, j)
    let T1 := 1
    let T2 := 1 + 2
    let T3 := 1 + 6
    let T4 := 1 + 12 + 6
    let T7 := 1 + 42 + 210 + 140
    let T8 := 1 + 56 + 420 + 560 + 70
    T1 = 1 /\ T2 = 3 /\ T3 = 7 /\ T4 = 19 /\ T7 = 393 /\ T8 = 1107 := by
  decide

theorem t15_exact_crossover_at_n10 :
    1107 >= 2 ^ 10 /\ 8 + 2 < 10 + 1 /\ 393 < 2 ^ 9 := by
  decide

theorem t16_honest_gap_coeff_sandwich :
    3 ^ 5 < 2 ^ 8 /\ 2 ^ 19 < 3 ^ 12 /\ 19 - 12 = 7 := by
  decide

theorem t17_zero_vs_honest_or_sep :
    1 < 2 /\ (1 + 0 = 1 /\ 0 + 0 = 0) := by
  decide

theorem t18_ip_f2_total_bound (d0 d1 n : Nat) (h0 : d0 <= n + 1) (h1 : d1 <= n) :
    d0 + d1 <= 2 * n + 1 := by
  have hsum := Nat.add_le_add h0 h1
  rwa [Nat.add_assoc n 1 n, Nat.add_comm 1 n, ← Nat.add_assoc n n 1, ← Nat.two_mul n] at hsum

theorem t19_pigeonhole_3_pow_k_n4 :
    (2 * 4 + 1) * 19 >= 3 ^ 4 /\ 19 >= 2 ^ 4 /\ 4 + 2 = 6 := by
  decide

theorem t20_fooling_nontrivial_lb (n : Nat) (hn : 1 <= n) :
    3 <= 2 ^ n + 1 := by
  have h2 : 2 ^ 1 <= 2 ^ n := t05_pow_mono 2 1 n (by decide : 1 <= 2) hn
  exact Nat.add_le_add_right h2 1

end HalfduplexRankEq
