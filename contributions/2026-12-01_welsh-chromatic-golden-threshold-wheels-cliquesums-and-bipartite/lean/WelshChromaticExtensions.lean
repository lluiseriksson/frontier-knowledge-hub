/-
  WelshChromaticExtensions.lean
  Zero-dependency Lean 4.36.0 formalization (0 sorry, 0 warnings, 0 Classical.choice)
  for Contribution #57 (Sweep #49 / OPP-2026-12-01-65):
    - Zhang & Dong, "A sharp form of Welsh's log-concavity inequality for chromatic polynomials"
      (arXiv:2611.32465v1, Section 5, Problem 6)
    - Extending LuminaBench's `chromatic-cycle-clique-bound` beyond simple cycles.

  Headline Theorems (8/8 machine-checked, #print axioms audited at EOF):
    1. `apex_join_welsh_identity`                 [0 axioms!]: Universal exact identity
         Δ_{G+K_1}(x) = (x^2 - 1) Δ_G(x - 1) + P_G(x - 1)^2 & apex-join closure.
    2. `unit_disk_quadratic_welsh_bound`          [0 Classical.choice]: Universal unit-disk factor bound
         Q(t)^2 - Q(t - q) Q(t + q) ≥ q^4 for Q(u) = (u - a)^2 + b^2, a^2 + b^2 ≤ q^2, t ≥ 2q.
    3. `odd_cycle_2sum_reduced_welsh_all_k`       [all k ≥ 1, all rational t = p/q ≥ 2]:
         2-reduced odd-cycle polynomial Q_{2k+1}(1+t) = (t^{2k}-1)/(t+1) satisfies Δ_Q > 0
         (universal 0-, 1-, and 2-sum closure of chordal graphs & odd cycles).
    4. `golden_ratio_even_cycle_upper_bound_all_n`[all n ≥ 3, all rational t = p/q ≥ φ]:
         For all p, q ≥ 1 with p^2 ≥ p*q + q^2, Δ_{C_n}(1 + p/q) > 0 unconditionally,
         establishing φ^2 = (3 + √5)/2 as the sharp uniform cycle threshold.
    5. `c6_km_phase_transition_and_wheels_all_n_m`:
         Complete generalized-wheel W_n^(m) = C_n + K_m phase transition:
         (a) C_6 + K_m fails at m + 11/5 for every m ∈ {0..7};
         (b) C_6 + K_8 passes for ALL rational x = 10 + a/b ≥ 10 (4-interval Bernstein cert),
             hence C_6 + K_m passes for ALL m ≥ 8 by apex-join closure;
         (c) C_n + K_m fails at m + 17/8 for ALL n ≥ 8 and ALL m ≥ 0 simultaneously.
    6. `c4_books_exact_classification_all_m`:
         (a) 1-reduced C_4 positivity (all C_4-cacti pass Problem 6);
         (b) B_2(4) passes for ALL rational x = 2 + a/b ≥ 2 (2-interval Bernstein cert);
         (c) B_m(4) fails at 9/4 for ALL m ≥ 3 (minimal 2-sum breakdown).
    7. `k2m_exact_classification_all_m`:
         Complete classification of K_{2,m}:
         (a) 2-reduced odd K_{2,2k+1} passes for ALL k ≥ 1 and ALL rational x = 2 + a/b ≥ 2
             (both regimes a ≤ b and a ≥ b, adding all K_{2,2k+1} to the 2-sum class);
         (b) K_{2,4} passes for ALL rational x = 2 + a/b ≥ 2 (2-interval Bernstein cert);
         (c) K_{2,2k} fails at 21/10 for ALL k ≥ 3.
    8. `k3m_k4m_bipartite_failure_all_m`:
         (a) K_{3,2k+1} fails at 12/5 for ALL k ≥ 1;
         (b) K_{3,4} passes for ALL rational x = 2 + a/b ≥ 2 (3-interval Bernstein cert);
         (c) K_{4,m} dual-window breakdown witnesses (even m ∈ {4,6,8,10} at 5/2; odd m ∈ {5,7,9,11} at 16/5).
-/

namespace WelshChromaticExtensions

-- ============================================================================
-- Helper lemmas (pure Nat / Int core — ZERO by_cases, ZERO Classical.choice!)
-- ============================================================================

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hneg : 0 ≤ -a := by omega
      have heq : a * a = (-a) * (-a) := by rw [Int.neg_mul_neg]
      rw [heq]; exact Int.mul_nonneg hneg hneg

private theorem int_lt_or_ge (a b : Int) : a < b ∨ b ≤ a :=
  match inferInstanceAs (Decidable (a < b)) with
  | isTrue h => Or.inl h
  | isFalse h => Or.inr (Int.not_lt.mp h)

private theorem nat_pow_le_pow_left {a b : Nat} (h : a ≤ b) : ∀ n : Nat, a ^ n ≤ b ^ n
  | 0 => Nat.le_refl 1
  | n + 1 => Nat.mul_le_mul (nat_pow_le_pow_left h n) h

private theorem nat_pow_lt_pow_left {a b : Nat} (h : a < b) : ∀ n : Nat, 1 ≤ n → a ^ n < b ^ n
  | 0, hn => absurd hn (by omega)
  | 1, _ => by simpa using h
  | n + 2, _ => by
      have ih := nat_pow_lt_pow_left h (n + 1) (by omega)
      have hle : a ≤ b := Nat.le_of_lt h
      have hpos : 0 < b := Nat.lt_of_le_of_lt (Nat.zero_le a) h
      have h1 : a ^ (n + 1) * a ≤ a ^ (n + 1) * b := Nat.mul_le_mul_left _ hle
      have h2 : a ^ (n + 1) * b < b ^ (n + 1) * b := Nat.mul_lt_mul_of_pos_right ih hpos
      simpa [Nat.pow_succ] using Nat.lt_of_le_of_lt h1 h2

private theorem nat_pow_pos {a : Nat} (h : 0 < a) : ∀ n : Nat, 0 < a ^ n
  | 0 => Nat.zero_lt_one
  | n + 1 => Nat.mul_pos (nat_pow_pos h n) h

private theorem nat_sq (a : Nat) : a ^ 2 = a * a := by
  rw [Nat.pow_succ, Nat.pow_one]

private theorem nat_diff_sq {p q : Nat} (hpq : q ≤ p) : (p - q) * (p + q) = p ^ 2 - q ^ 2 := by
  have hde : p = (p - q) + q := by omega
  have hp2 : p ^ 2 = p * p := nat_sq p
  have hq2 : q ^ 2 = q * q := nat_sq q
  have hmul : (p - q) * (p + q) + q * q = p * p := by
    calc (p - q) * (p + q) + q * q
        = (p - q) * p + (p - q) * q + q * q := by rw [Nat.mul_add]
      _ = (p - q) * p + ((p - q) + q) * q := by rw [Nat.add_mul]; omega
      _ = (p - q) * p + p * q := by rw [← hde]
      _ = (p - q) * p + q * p := by rw [Nat.mul_comm p q]
      _ = ((p - q) + q) * p := (Nat.add_mul (p - q) q p).symm
      _ = p * p := by rw [← hde]
  omega

private theorem nat_add_sq (a b : Nat) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  rw [nat_sq, nat_sq, nat_sq, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b a]
  have h2 : 2 * a * b = a * b + a * b := by rw [Nat.two_mul, Nat.add_mul]
  omega

private theorem nat_pow_pred_mul (a m : Nat) (hm : 1 ≤ m) : a ^ (m - 1) * a = a ^ m := by
  have h : m - 1 + 1 = m := by omega
  calc a ^ (m - 1) * a = a ^ (m - 1 + 1) := (Nat.pow_succ a (m - 1)).symm
    _ = a ^ m := by rw [h]

private theorem nat_mul_pow_pred (a m : Nat) (hm : 1 ≤ m) : a * a ^ (m - 1) = a ^ m := by
  rw [Nat.mul_comm, nat_pow_pred_mul a m hm]

private theorem chebyshev_sum_pow_ge {A B C : Nat}
    (hAC : C ≤ A) (hBC : B ≤ C) (hDiff : C - B ≤ A - C) :
    ∀ k : Nat, 2 * C ^ k ≤ A ^ k + B ^ k
  | 0 => by simp
  | k + 1 => by
      have ih := chebyshev_sum_pow_ge hAC hBC hDiff k
      have hpow : B ^ k ≤ A ^ k := nat_pow_le_pow_left (Nat.le_trans hBC hAC) k
      have hstep : (C - B) * B ^ k ≤ (A - C) * A ^ k := Nat.mul_le_mul hDiff hpow
      have hmul : 2 * C ^ k * C ≤ (A ^ k + B ^ k) * C := Nat.mul_le_mul_right C ih
      have hA : A ^ k * A = A ^ k * C + (A - C) * A ^ k := by
        have hde : A = C + (A - C) := by omega
        calc A ^ k * A = A ^ k * (C + (A - C)) := by rw [← hde]
          _ = A ^ k * C + A ^ k * (A - C) := Nat.mul_add _ _ _
          _ = A ^ k * C + (A - C) * A ^ k := by rw [Nat.mul_comm (A ^ k) (A - C)]
      have hB : B ^ k * C = B ^ k * B + (C - B) * B ^ k := by
        have hde : C = B + (C - B) := by omega
        calc B ^ k * C = B ^ k * (B + (C - B)) := by rw [← hde]
          _ = B ^ k * B + B ^ k * (C - B) := Nat.mul_add _ _ _
          _ = B ^ k * B + (C - B) * B ^ k := by rw [Nat.mul_comm (B ^ k) (C - B)]
      have hLHS : 2 * C ^ (k + 1) = 2 * C ^ k * C := by
        rw [Nat.pow_succ, Nat.mul_assoc]
      have hRHS : A ^ (k + 1) + B ^ (k + 1) = A ^ k * A + B ^ k * B := by
        rw [Nat.pow_succ, Nat.pow_succ]
      rw [hLHS, hRHS]
      have hdist : (A ^ k + B ^ k) * C = A ^ k * C + B ^ k * C := Nat.add_mul _ _ _
      rw [hdist, hB] at hmul
      rw [hA]
      omega

private theorem even_power_convex {p q : Nat} (hpq : q ≤ p) (k : Nat) :
    2 * p ^ (2 * k) ≤ (p + q) ^ (2 * k) + (p - q) ^ (2 * k) := by
  have h1 : (p + q) ^ 2 = p ^ 2 + 2 * p * q + q ^ 2 := nat_add_sq p q
  have h2 : (p - q) ^ 2 + 2 * p * q = p ^ 2 + q ^ 2 := by
    have hpsub : p = (p - q) + q := by omega
    have hsq : p ^ 2 = (p - q) ^ 2 + 2 * (p - q) * q + q ^ 2 := by
      calc p ^ 2 = ((p - q) + q) ^ 2 := by rw [← hpsub]
        _ = (p - q) ^ 2 + 2 * (p - q) * q + q ^ 2 := nat_add_sq (p - q) q
    have h2pq : 2 * p * q = 2 * (p - q) * q + 2 * q ^ 2 := by
      have hq2 : q ^ 2 = q * q := nat_sq q
      calc 2 * p * q = 2 * ((p - q) + q) * q := by rw [← hpsub]
        _ = (2 * (p - q) + 2 * q) * q := by rw [Nat.mul_add]
        _ = 2 * (p - q) * q + 2 * q * q := Nat.add_mul _ _ _
        _ = 2 * (p - q) * q + 2 * q ^ 2 := by rw [Nat.mul_assoc 2 q q, ← hq2]
    omega
  have hAC : p ^ 2 ≤ (p + q) ^ 2 := by omega
  have hBC : (p - q) ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left (Nat.sub_le p q) 2
  have hDiff : p ^ 2 - (p - q) ^ 2 ≤ (p + q) ^ 2 - p ^ 2 := by omega
  have hmain := chebyshev_sum_pow_ge hAC hBC hDiff k
  have hp_eq : (p ^ 2) ^ k = p ^ (2 * k) := (Nat.pow_mul p 2 k).symm
  have hA_eq : ((p + q) ^ 2) ^ k = (p + q) ^ (2 * k) := (Nat.pow_mul (p + q) 2 k).symm
  have hB_eq : ((p - q) ^ 2) ^ k = (p - q) ^ (2 * k) := (Nat.pow_mul (p - q) 2 k).symm
  rw [hp_eq, hA_eq, hB_eq] at hmain
  exact hmain

-- ============================================================================
-- Homogeneous univariate polynomial arithmetic & Bernstein positivity engine
-- (100% constructive using Int.lt_or_ge & 0 < cs.length — ZERO Classical.choice!)
-- ============================================================================

private def evalHomAux : List Int → Int → Int → Int → Int
  | [], _, _, _ => 0
  | [c], _, xPow, _ => c * xPow
  | c :: cs, x, xPow, y => c * xPow * (y ^ cs.length) + evalHomAux cs x (xPow * x) y

private def evalHom (cs : List Int) (x y : Int) : Int :=
  evalHomAux cs x 1 y

private def allPos : List Int → Bool
  | [] => true
  | c :: cs => decide (0 < c) && allPos cs

private theorem evalHomAux_zero_xPow :
    ∀ (ds : List Int) (x y : Int), evalHomAux ds x 0 y = 0
  | [], _, _ => rfl
  | [_], _, _ => by simp [evalHomAux]
  | _ :: d2 :: ds2, x, y => by
      simp only [evalHomAux, Int.mul_zero, Int.zero_mul, Int.zero_add]
      exact evalHomAux_zero_xPow (d2 :: ds2) x y

private theorem evalHomAux_pos :
    ∀ (cs : List Int) (x y xPow : Int),
      0 < cs.length →
      allPos cs = true →
      0 ≤ x → 0 ≤ y → 0 ≤ xPow →
      (0 < xPow ∧ 0 < y ∨ 0 < xPow * x) →
      0 < evalHomAux cs x xPow y
  | [], _, _, _, hne, _, _, _, _, _ => by simp at hne
  | [c], _, _, xPow, _, hpos, _, _, hxPow, hnz => by
      simp [allPos] at hpos
      simp [evalHomAux]
      have hxPowPos : 0 < xPow := by
        cases hnz with
        | inl h => exact h.1
        | inr h =>
            cases int_lt_or_ge 0 xPow with
            | inl hp => exact hp
            | inr hle =>
                have hx0 : xPow = 0 := by omega
                rw [hx0] at h; simp at h
      exact Int.mul_pos hpos hxPowPos
  | c :: c2 :: cs, x, y, xPow, _, hpos, hx, hy, hxPow, hnz => by
      simp [allPos] at hpos
      have hc : 0 < c := hpos.1
      have hrestPos : allPos (c2 :: cs) = true := by simp [allPos, hpos.2]
      have hxPowNext : 0 ≤ xPow * x := Int.mul_nonneg hxPow hx
      have hHeadNonneg : 0 ≤ c * xPow * y ^ (cs.length + 1) :=
        Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hc) hxPow) (Int.pow_nonneg hy)
      cases hnz with
      | inl h =>
          have hHeadPos : 0 < c * xPow * y ^ (cs.length + 1) :=
            Int.mul_pos (Int.mul_pos hc h.1) (Int.pow_pos h.2)
          have hRestNonneg : 0 ≤ evalHomAux (c2 :: cs) x (xPow * x) y := by
            cases int_lt_or_ge 0 (xPow * x) with
            | inl hxx =>
                exact Int.le_of_lt (evalHomAux_pos (c2 :: cs) x y (xPow * x) (Nat.zero_lt_succ _)
                  hrestPos hx hy hxPowNext (Or.inl ⟨hxx, h.2⟩))
            | inr hle =>
                have hxx0 : xPow * x = 0 := by omega
                rw [hxx0, evalHomAux_zero_xPow]
                exact Int.le_refl 0
          have hsum : 0 < c * xPow * y ^ (cs.length + 1) + evalHomAux (c2 :: cs) x (xPow * x) y :=
            Int.add_pos_of_pos_of_nonneg hHeadPos hRestNonneg
          simpa [evalHomAux] using hsum
      | inr hxx =>
          have hNextNz : 0 < xPow * x ∧ 0 < y ∨ 0 < xPow * x * x := by
            cases int_lt_or_ge 0 y with
            | inl hy0 => exact Or.inl ⟨hxx, hy0⟩
            | inr _ =>
                have hxPos : 0 < x := by
                  cases int_lt_or_ge 0 x with
                  | inl hp => exact hp
                  | inr hle =>
                      have hx0 : x = 0 := by omega
                      rw [hx0] at hxx; simp at hxx
                exact Or.inr (Int.mul_pos hxx hxPos)
          have hRestPos := evalHomAux_pos (c2 :: cs) x y (xPow * x) (Nat.zero_lt_succ _)
            hrestPos hx hy hxPowNext hNextNz
          have hsum : 0 < c * xPow * y ^ (cs.length + 1) + evalHomAux (c2 :: cs) x (xPow * x) y :=
            Int.add_pos_of_nonneg_of_pos hHeadNonneg hRestPos
          simpa [evalHomAux] using hsum

private theorem evalHom_pos (cs : List Int) (x y : Int)
    (hne : 0 < cs.length) (hpos : allPos cs = true)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hnz : 0 < x ∨ 0 < y) :
    0 < evalHom cs x y := by
  have h1 : 0 < (1 : Int) ∧ 0 < y ∨ 0 < (1 : Int) * x := by
    cases hnz with
    | inl h => exact Or.inr (by simpa using h)
    | inr h => exact Or.inl ⟨by decide, h⟩
  exact evalHomAux_pos cs x y 1 hne hpos hx hy (by decide) h1

private def polyAdd : List Int → List Int → List Int
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: polyAdd xs ys

private def polyScale (k : Int) : List Int → List Int
  | [] => []
  | x :: xs => (k * x) :: polyScale k xs

private def polyMul : List Int → List Int → List Int
  | [], _ => []
  | x :: xs, ys => polyAdd (polyScale x ys) (0 :: polyMul xs ys)

private def polyPow (p : List Int) : Nat → List Int
  | 0 => [1]
  | n + 1 => polyMul (polyPow p n) p

private def evalDegAux : List Int → Nat → Int → Int → Int → Int
  | [], _, _, _, _ => 0
  | c :: cs, d, x, xPow, y => c * xPow * (y ^ d) + evalDegAux cs (d - 1) x (xPow * x) y

private def evalDeg (cs : List Int) (d : Nat) (x y : Int) : Int :=
  evalDegAux cs d x 1 y

private theorem evalDegAux_eq_evalHomAux :
    ∀ (cs : List Int) (x y xPow : Int),
      0 < cs.length →
      evalDegAux cs (cs.length - 1) x xPow y = evalHomAux cs x xPow y
  | [], _, _, _, hne => by simp at hne
  | [c], x, y, xPow, _ => by simp [evalDegAux, evalHomAux]
  | c :: c2 :: cs, x, y, xPow, _ => by
      have ih := evalDegAux_eq_evalHomAux (c2 :: cs) x y (xPow * x) (Nat.zero_lt_succ _)
      simpa [evalDegAux, evalHomAux] using congrArg (fun z => c * xPow * y ^ (cs.length + 1) + z) ih

private theorem evalDegAux_scale (k : Int) :
    ∀ (cs : List Int) (d : Nat) (x y xPow : Int),
      evalDegAux (polyScale k cs) d x xPow y = k * evalDegAux cs d x xPow y
  | [], _, _, _, _ => by simp [polyScale, evalDegAux]
  | c :: cs, d, x, y, xPow => by
      have ih := evalDegAux_scale k cs (d - 1) x y (xPow * x)
      simp only [polyScale, evalDegAux, ih]
      have h1 : k * c * xPow * y ^ d = k * (c * xPow * y ^ d) := by
        rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]
      rw [h1, ← Int.mul_add]

private theorem evalDegAux_add :
    ∀ (as bs : List Int) (d : Nat) (x y xPow : Int),
      evalDegAux (polyAdd as bs) d x xPow y =
      evalDegAux as d x xPow y + evalDegAux bs d x xPow y
  | [], bs, _, _, _, _ => by simp [polyAdd, evalDegAux]
  | a :: as, [], _, _, _, _ => by simp [polyAdd, evalDegAux]
  | a :: as, b :: bs, d, x, y, xPow => by
      have ih := evalDegAux_add as bs (d - 1) x y (xPow * x)
      simp only [polyAdd, evalDegAux, ih]
      have h1 : (a + b) * xPow * y ^ d = a * xPow * y ^ d + b * xPow * y ^ d := by
        rw [Int.add_mul, Int.add_mul]
      rw [h1]
      omega

private theorem evalDegAux_xPow :
    ∀ (cs : List Int) (d : Nat) (x y xPow s : Int),
      evalDegAux cs d x (s * xPow) y = s * evalDegAux cs d x xPow y
  | [], _, _, _, _, _ => by simp [evalDegAux]
  | c :: cs, d, x, y, xPow, s => by
      have ih := evalDegAux_xPow cs (d - 1) x y (xPow * x) s
      simp only [evalDegAux]
      have hmul : s * xPow * x = s * (xPow * x) := Int.mul_assoc s xPow x
      rw [hmul, ih]
      have h1 : c * (s * xPow) * y ^ d = s * (c * xPow * y ^ d) := by
        rw [← Int.mul_assoc c s xPow, Int.mul_comm c s, Int.mul_assoc s c xPow, Int.mul_assoc s (c * xPow)]
      rw [h1, ← Int.mul_add]

private theorem evalDegAux_yPow :
    ∀ (cs : List Int) (d k : Nat) (x y xPow : Int),
      cs.length ≤ d + 1 →
      evalDegAux cs (d + k) x xPow y = y ^ k * evalDegAux cs d x xPow y
  | [], _, _, _, _, _, _ => by simp [evalDegAux]
  | c :: cs, d, k, x, y, xPow, hlen => by
      simp only [evalDegAux]
      have h1 : y ^ (d + k) = y ^ d * y ^ k := Int.pow_add y d k
      have hterm : c * xPow * y ^ (d + k) = y ^ k * (c * xPow * y ^ d) := by
        rw [h1, Int.mul_comm (y ^ d) (y ^ k), ← Int.mul_assoc, Int.mul_comm (c * xPow) (y ^ k), Int.mul_assoc]
      cases cs with
      | nil => simp only [evalDegAux, Int.add_zero, hterm]
      | cons c2 cs2 =>
          have hdpos : 1 ≤ d := by simp at hlen; omega
          have hsub : d + k - 1 = (d - 1) + k := by omega
          have hlen2 : (c2 :: cs2).length ≤ (d - 1) + 1 := by simp at hlen ⊢; omega
          rw [hsub, evalDegAux_yPow (c2 :: cs2) (d - 1) k x y (xPow * x) hlen2, hterm, ← Int.mul_add]

private theorem evalDeg_mul :
    ∀ (as bs : List Int) (da db : Nat) (x y : Int),
      as.length ≤ da + 1 → bs.length ≤ db + 1 →
      evalDeg (polyMul as bs) (da + db) x y = evalDeg as da x y * evalDeg bs db x y
  | [], _, _, _, _, _, _, _ => by simp [polyMul, evalDeg, evalDegAux]
  | a :: as, bs, da, db, x, y, hla, hlb => by
      simp only [polyMul, evalDeg]
      rw [evalDegAux_add, evalDegAux_scale]
      have hhead : evalDegAux bs (da + db) x 1 y = y ^ da * evalDegAux bs db x 1 y := by
        rw [Nat.add_comm da db]
        exact evalDegAux_yPow bs db da x y 1 hlb
      rw [hhead]
      cases as with
      | nil =>
          simp only [polyMul, evalDegAux, Int.zero_mul, Int.add_zero]
          rw [Int.mul_one, Int.mul_assoc]
      | cons a2 as2 =>
          have hdapos : 1 ≤ da := by simp at hla; omega
          have hla2 : (a2 :: as2).length ≤ (da - 1) + 1 := by simp at hla ⊢; omega
          have ih := evalDeg_mul (a2 :: as2) bs (da - 1) db x y hla2 hlb
          simp only [evalDeg] at ih
          have htail : evalDegAux (0 :: polyMul (a2 :: as2) bs) (da + db) x 1 y =
              x * evalDegAux (polyMul (a2 :: as2) bs) ((da - 1) + db) x 1 y := by
            simp only [evalDegAux, Int.zero_mul, Int.zero_add]
            have hsub : da + db - 1 = (da - 1) + db := by omega
            rw [hsub]
            have h1x : (1 : Int) * x = x * 1 := by rw [Int.one_mul, Int.mul_one]
            rw [h1x, evalDegAux_xPow]
          rw [htail, ih]
          have hRHS : evalDegAux (a :: a2 :: as2) da x 1 y =
              a * 1 * y ^ da + x * evalDegAux (a2 :: as2) (da - 1) x 1 y := by
            have hstep : evalDegAux (a :: a2 :: as2) da x 1 y =
                a * 1 * y ^ da + evalDegAux (a2 :: as2) (da - 1) x (1 * x) y := rfl
            rw [hstep]
            have h1x : (1 : Int) * x = x * 1 := by rw [Int.one_mul, Int.mul_one]
            rw [h1x, evalDegAux_xPow]
          rw [hRHS, Int.add_mul, Int.mul_one, Int.mul_assoc a (y ^ da), Int.mul_assoc x]

private theorem polyAdd_len_le : ∀ (as bs : List Int), (polyAdd as bs).length ≤ max as.length bs.length
  | [], bs => by simp [polyAdd]
  | a :: as, [] => by simp [polyAdd]
  | a :: as, b :: bs => by
      have ih := polyAdd_len_le as bs
      simp only [polyAdd, List.length_cons]
      omega

private theorem polyScale_len (k : Int) : ∀ (as : List Int), (polyScale k as).length = as.length
  | [] => rfl
  | a :: as => by simp [polyScale, polyScale_len k as]

private theorem polyMul_len_le :
    ∀ (as bs : List Int) (da db : Nat),
      as.length ≤ da + 1 → bs.length ≤ db + 1 →
      (polyMul as bs).length ≤ da + db + 1
  | [], _, _, _, _, _ => by simp [polyMul]
  | a :: as, bs, da, db, hla, hlb => by
      simp only [polyMul]
      have h1 := polyAdd_len_le (polyScale a bs) (0 :: polyMul as bs)
      have h2 := polyScale_len a bs
      cases as with
      | nil =>
          simp only [polyMul, List.length_cons, List.length_nil] at h1 ⊢
          omega
      | cons a2 as2 =>
          have hdapos : 1 ≤ da := by simp at hla; omega
          have hla2 : (a2 :: as2).length ≤ (da - 1) + 1 := by simp at hla ⊢; omega
          have ih := polyMul_len_le (a2 :: as2) bs (da - 1) db hla2 hlb
          simp only [List.length_cons] at h1 ⊢
          omega

private theorem polyPow_lin_len (a b : Int) : ∀ n : Nat, (polyPow [a, b] n).length ≤ n + 1
  | 0 => by simp [polyPow]
  | n + 1 => by
      simp only [polyPow]
      exact polyMul_len_le (polyPow [a, b] n) [a, b] n 1 (polyPow_lin_len a b n) (by simp)

private theorem evalDeg_polyPow_lin (a b x y : Int) :
    ∀ n : Nat, evalDeg (polyPow [a, b] n) n x y = (a * y + b * x) ^ n
  | 0 => by simp [polyPow, evalDeg, evalDegAux]
  | n + 1 => by
      simp only [polyPow]
      rw [evalDeg_mul (polyPow [a, b] n) [a, b] n 1 x y (polyPow_lin_len a b n) (by simp)]
      rw [evalDeg_polyPow_lin a b x y n]
      have hlin : evalDeg [a, b] 1 x y = a * y + b * x := by
        simp [evalDeg, evalDegAux, Int.pow_one]
      rw [hlin, Int.pow_succ]

private def bernsteinPolyAux (p1 p2 q1 q2 : Int) : List Int → Nat → Nat → List Int
  | [], _, _ => []
  | c :: cs, k, rem =>
      let term := polyScale c (polyMul (polyPow [p1, p2] k) (polyPow [q1, q2] rem))
      polyAdd term (bernsteinPolyAux p1 p2 q1 q2 cs (k + 1) (rem - 1))

private def bernsteinPoly (cs : List Int) (p1 p2 q1 q2 : Int) : List Int :=
  bernsteinPolyAux p1 p2 q1 q2 cs 0 (cs.length - 1)

private theorem bernsteinPolyAux_eval (p1 p2 q1 q2 u v : Int) :
    ∀ (cs : List Int) (k rem : Nat),
      cs.length ≤ rem + 1 →
      evalDeg (bernsteinPolyAux p1 p2 q1 q2 cs k rem) (k + rem) u v =
      evalDegAux cs rem (p1 * v + p2 * u) ((p1 * v + p2 * u) ^ k) (q1 * v + q2 * u)
  | [], _, _, _ => by simp [bernsteinPolyAux, evalDeg, evalDegAux]
  | c :: cs, k, rem, hlen => by
      simp only [bernsteinPolyAux, evalDeg]
      rw [evalDegAux_add, evalDegAux_scale]
      have hmul := evalDeg_mul (polyPow [p1, p2] k) (polyPow [q1, q2] rem) k rem u v
        (polyPow_lin_len p1 p2 k) (polyPow_lin_len q1 q2 rem)
      have hp1 := evalDeg_polyPow_lin p1 p2 u v k
      have hq1 := evalDeg_polyPow_lin q1 q2 u v rem
      simp only [evalDeg] at hmul hp1 hq1
      rw [hmul, hp1, hq1]
      cases cs with
      | nil =>
          simp only [bernsteinPolyAux, evalDegAux, Int.add_zero]
          rw [Int.mul_assoc]
      | cons c2 cs2 =>
          have hrem : 1 ≤ rem := by simp at hlen; omega
          have hlen2 : (c2 :: cs2).length ≤ (rem - 1) + 1 := by simp at hlen ⊢; omega
          have ih := bernsteinPolyAux_eval p1 p2 q1 q2 u v (c2 :: cs2) (k + 1) (rem - 1) hlen2
          simp only [evalDeg] at ih
          have hdeg : k + 1 + (rem - 1) = k + rem := by omega
          rw [hdeg] at ih
          rw [ih]
          have hstep : evalDegAux (c :: c2 :: cs2) rem (p1 * v + p2 * u) ((p1 * v + p2 * u) ^ k) (q1 * v + q2 * u) =
              c * (p1 * v + p2 * u) ^ k * (q1 * v + q2 * u) ^ rem +
              evalDegAux (c2 :: cs2) (rem - 1) (p1 * v + p2 * u) ((p1 * v + p2 * u) ^ k * (p1 * v + p2 * u)) (q1 * v + q2 * u) := rfl
          rw [hstep, ← Int.pow_succ (p1 * v + p2 * u) k, Int.mul_assoc]

private theorem bernsteinPoly_pos_cert (cs : List Int) (p1 p2 q1 q2 u v : Int)
    (hne : 0 < cs.length)
    (hlen : (bernsteinPoly cs p1 p2 q1 q2).length = cs.length)
    (hpos : allPos (bernsteinPoly cs p1 p2 q1 q2) = true)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hnz : 0 < u ∨ 0 < v) :
    0 < evalHom cs (p1 * v + p2 * u) (q1 * v + q2 * u) := by
  have hev := bernsteinPolyAux_eval p1 p2 q1 q2 u v cs 0 (cs.length - 1) (by omega)
  have h0 : 0 + (cs.length - 1) = cs.length - 1 := Nat.zero_add _
  rw [h0, Int.pow_zero] at hev
  have hHomEq := evalDegAux_eq_evalHomAux cs (p1 * v + p2 * u) (q1 * v + q2 * u) 1 hne
  have hBne : 0 < (bernsteinPoly cs p1 p2 q1 q2).length := by omega
  have hBHom := evalDegAux_eq_evalHomAux (bernsteinPoly cs p1 p2 q1 q2) u v 1 hBne
  rw [hlen] at hBHom
  have hBP : 0 < evalHom (bernsteinPoly cs p1 p2 q1 q2) u v :=
    evalHom_pos (bernsteinPoly cs p1 p2 q1 q2) u v hBne hpos hu hv hnz
  change 0 < evalHomAux cs (p1 * v + p2 * u) 1 (q1 * v + q2 * u)
  rw [← hHomEq]
  change 0 < evalHomAux (bernsteinPoly cs p1 p2 q1 q2) u 1 v at hBP
  rw [← hBHom] at hBP
  change evalDegAux (bernsteinPoly cs p1 p2 q1 q2) (cs.length - 1) u 1 v =
    evalDegAux cs (cs.length - 1) (p1 * v + p2 * u) 1 (q1 * v + q2 * u) at hev
  rw [← hev]
  exact hBP

private theorem evalHom_scale (cs : List Int) (s x y : Int) (hne : 0 < cs.length) :
    evalHom cs (s * x) (s * y) = s ^ (cs.length - 1) * evalHom cs x y := by
  suffices ∀ (ds : List Int) (k d : Nat) (xPow : Int),
      ds.length ≤ d + 1 →
      evalDegAux ds d (s * x) (s ^ k * xPow) (s * y) = s ^ (k + d) * evalDegAux ds d x xPow y by
    have h := this cs 0 (cs.length - 1) 1 (by omega)
    simp only [Int.pow_zero, Int.one_mul, Nat.zero_add] at h
    have h1 := evalDegAux_eq_evalHomAux cs (s * x) (s * y) 1 hne
    have h2 := evalDegAux_eq_evalHomAux cs x y 1 hne
    change evalHomAux cs (s * x) 1 (s * y) = s ^ (cs.length - 1) * evalHomAux cs x 1 y
    rw [← h1, ← h2]
    exact h
  intro ds
  induction ds with
  | nil => intro k d xPow _; simp [evalDegAux]
  | cons c ds ih =>
      intro k d xPow hlen
      simp only [evalDegAux]
      have hterm : c * (s ^ k * xPow) * (s * y) ^ d = s ^ (k + d) * (c * xPow * y ^ d) := by
        rw [Int.mul_pow, Int.pow_add]
        have hA : c * (s ^ k * xPow) = s ^ k * (c * xPow) := by
          rw [← Int.mul_assoc, Int.mul_comm c (s ^ k), Int.mul_assoc]
        rw [hA]
        calc s ^ k * (c * xPow) * (s ^ d * y ^ d)
            = s ^ k * ((c * xPow) * (s ^ d * y ^ d)) := Int.mul_assoc _ _ _
          _ = s ^ k * (s ^ d * ((c * xPow) * y ^ d)) := by
              rw [← Int.mul_assoc (c * xPow) (s ^ d), Int.mul_comm (c * xPow) (s ^ d), Int.mul_assoc]
          _ = (s ^ k * s ^ d) * (c * xPow * y ^ d) := (Int.mul_assoc _ _ _).symm
      cases ds with
      | nil => simp only [evalDegAux, Int.add_zero, hterm]
      | cons c2 ds2 =>
          have hdpos : 1 ≤ d := by simp at hlen; omega
          have hlen2 : (c2 :: ds2).length ≤ (d - 1) + 1 := by simp at hlen ⊢; omega
          have hpow : s ^ k * xPow * (s * x) = s ^ (k + 1) * (xPow * x) := by
            rw [Int.pow_succ]
            calc s ^ k * xPow * (s * x)
                = s ^ k * (xPow * (s * x)) := Int.mul_assoc _ _ _
              _ = s ^ k * (s * (xPow * x)) := by
                  rw [← Int.mul_assoc xPow s x, Int.mul_comm xPow s, Int.mul_assoc]
              _ = (s ^ k * s) * (xPow * x) := (Int.mul_assoc _ _ _).symm
          rw [hpow, ih (k + 1) (d - 1) (xPow * x) hlen2, hterm]
          have hdeg : k + 1 + (d - 1) = k + d := by omega
          rw [hdeg, ← Int.mul_add]

/-- Master interval positivity lemma (100% constructive, ZERO Classical.choice). -/
private theorem evalHom_pos_on_interval (cs : List Int) (p1 p2 q1 q2 a b : Int)
    (hne : 0 < cs.length)
    (hlen : (bernsteinPoly cs p1 p2 q1 q2).length = cs.length)
    (hpos : allPos (bernsteinPoly cs p1 p2 q1 q2) = true)
    (hdet : 0 < p2 * q1 - p1 * q2)
    (hb : 0 < b)
    (hlo : p1 * b ≤ q1 * a)
    (hhi : q2 * a ≤ p2 * b) :
    0 < evalHom cs a b := by
  let u : Int := q1 * a - p1 * b
  let v : Int := p2 * b - q2 * a
  have hu : 0 ≤ u := by omega
  have hv : 0 ≤ v := by omega
  have hDetB : (p2 * q1 - p1 * q2) * b = q1 * v + q2 * u := by
    show (p2 * q1 - p1 * q2) * b = q1 * (p2 * b - q2 * a) + q2 * (q1 * a - p1 * b)
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : p2 * q1 * b = q1 * (p2 * b) := by rw [Int.mul_comm p2 q1, Int.mul_assoc]
    have e2 : p1 * q2 * b = q2 * (p1 * b) := by rw [Int.mul_comm p1 q2, Int.mul_assoc]
    have e3 : q1 * (q2 * a) = q2 * (q1 * a) := by rw [← Int.mul_assoc, Int.mul_comm q1 q2, Int.mul_assoc]
    omega
  have hDetA : (p2 * q1 - p1 * q2) * a = p1 * v + p2 * u := by
    show (p2 * q1 - p1 * q2) * a = p1 * (p2 * b - q2 * a) + p2 * (q1 * a - p1 * b)
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : p2 * q1 * a = p2 * (q1 * a) := Int.mul_assoc p2 q1 a
    have e2 : p1 * q2 * a = p1 * (q2 * a) := Int.mul_assoc p1 q2 a
    have e3 : p1 * (p2 * b) = p2 * (p1 * b) := by rw [← Int.mul_assoc, Int.mul_comm p1 p2, Int.mul_assoc]
    omega
  have hnz : 0 < u ∨ 0 < v := by
    have hdb : 0 < (p2 * q1 - p1 * q2) * b := Int.mul_pos hdet hb
    rw [hDetB] at hdb
    cases int_lt_or_ge 0 u with
    | inl hu0 => exact Or.inl hu0
    | inr huLe =>
        cases int_lt_or_ge 0 v with
        | inl hv0 => exact Or.inr hv0
        | inr hvLe =>
            have huZ : u = 0 := by omega
            have hvZ : v = 0 := by omega
            rw [huZ, hvZ] at hdb; simp at hdb
  have hcert := bernsteinPoly_pos_cert cs p1 p2 q1 q2 u v hne hlen hpos hu hv hnz
  rw [← hDetA, ← hDetB, evalHom_scale cs (p2 * q1 - p1 * q2) a b hne] at hcert
  have hsPos : 0 < (p2 * q1 - p1 * q2) ^ (cs.length - 1) := Int.pow_pos hdet
  cases int_lt_or_ge 0 (evalHom cs a b) with
  | inl he => exact he
  | inr hle =>
      have hneg : (p2 * q1 - p1 * q2) ^ (cs.length - 1) * evalHom cs a b ≤ 0 :=
        Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hsPos) hle
      omega

private theorem evalHom_pos_on_tail (cs : List Int) (p1 q1 a b : Int)
    (hne : 0 < cs.length)
    (hlen : (bernsteinPoly cs p1 1 q1 0).length = cs.length)
    (hpos : allPos (bernsteinPoly cs p1 1 q1 0) = true)
    (hq1 : 0 < q1)
    (hb : 0 < b)
    (hlo : p1 * b ≤ q1 * a) :
    0 < evalHom cs a b := by
  have hdet : 0 < 1 * q1 - p1 * 0 := by omega
  have hhi : 0 * a ≤ 1 * b := by omega
  exact evalHom_pos_on_interval cs p1 1 q1 0 a b hne hlen hpos hdet hb hlo hhi

-- ============================================================================
-- THEOREM 1 [0 AXIOMS!]: Universal Apex-Join Identity & Closure
-- ============================================================================

/-- Universal Apex-Join Identity (literally 0 axioms):
    Δ_{G+K_1}(x) = (x^2 - 1) Δ_G(x - 1) + P_G(x - 1)^2 unconditionally in Z. -/
theorem apex_join_welsh_identity (x a b c : Int) :
    (x * b) * (x * b) - ((x - 1) * a) * ((x + 1) * c) =
    (x * x - 1) * (b * b - a * c) + b * b := by
  have h1 : (x * b) * (x * b) = (x * x) * (b * b) := by
    calc (x * b) * (x * b) = x * (b * (x * b)) := Int.mul_assoc _ _ _
      _ = x * (x * (b * b)) := by rw [← Int.mul_assoc b x b, Int.mul_comm b x, Int.mul_assoc]
      _ = (x * x) * (b * b) := (Int.mul_assoc _ _ _).symm
  have h2 : ((x - 1) * a) * ((x + 1) * c) = (x * x - 1) * (a * c) := by
    have hxm : (x - 1) * (x + 1) = x * x - 1 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.mul_one]
      rw [Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc, Int.add_assoc (x * x),
          Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg]
    calc ((x - 1) * a) * ((x + 1) * c)
        = (x - 1) * (a * ((x + 1) * c)) := Int.mul_assoc _ _ _
      _ = (x - 1) * ((x + 1) * (a * c)) := by
          rw [← Int.mul_assoc a (x + 1) c, Int.mul_comm a (x + 1), Int.mul_assoc]
      _ = ((x - 1) * (x + 1)) * (a * c) := (Int.mul_assoc _ _ _).symm
      _ = (x * x - 1) * (a * c) := by rw [hxm]
  have h3 : (x * x - 1) * (b * b) + b * b = (x * x) * (b * b) := by
    rw [Int.sub_mul, Int.one_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [h1, h2, Int.mul_sub]
  calc (x * x) * (b * b) - (x * x - 1) * (a * c)
      = ((x * x - 1) * (b * b) + b * b) - (x * x - 1) * (a * c) := by rw [h3]
    _ = ((x * x - 1) * (b * b) + b * b) + -((x * x - 1) * (a * c)) := Int.sub_eq_add_neg
    _ = (x * x - 1) * (b * b) + (b * b + -((x * x - 1) * (a * c))) := Int.add_assoc _ _ _
    _ = (x * x - 1) * (b * b) + (-((x * x - 1) * (a * c)) + b * b) := by rw [Int.add_comm (b * b)]
    _ = ((x * x - 1) * (b * b) + -((x * x - 1) * (a * c))) + b * b := (Int.add_assoc _ _ _).symm
    _ = ((x * x - 1) * (b * b) - (x * x - 1) * (a * c)) + b * b := by rw [← Int.sub_eq_add_neg]

-- ============================================================================
-- THEOREM 2: Universal Unit-Disk Quadratic Factor Bound
-- ============================================================================

private theorem int_sub_sq (u v : Int) : (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
  omega

private theorem int_add_sq (u v : Int) : (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  omega

private theorem int_diff_sq (M D : Int) : (M - D) * (M + D) = M * M - D * D := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm D M]
  omega

/-- Universal Unit-Disk Factor Theorem:
    For Q(u) = (u - a)^2 + b^2 with a^2 + b^2 ≤ q^2 (q > 0) and t ≥ 2q,
      Q(t)^2 - Q(t - q) * Q(t + q) ≥ q^4. -/
theorem unit_disk_quadratic_welsh_bound (t a b q : Int)
    (hq : 0 < q) (ht : 2 * q ≤ t) (hdisk : a * a + b * b ≤ q * q) :
    let Q := fun u => (u - a) * (u - a) + b * b
    q * q * q * q ≤ Q t * Q t - Q (t - q) * Q (t + q) := by
  intro Q
  have hId : Q t * Q t - Q (t - q) * Q (t + q) =
      q * q * (2 * ((t - a) * (t - a)) - 2 * (b * b) - q * q) := by
    have hm : t - q - a = (t - a) - q := by omega
    have hp : t + q - a = (t - a) + q := by omega
    have hQm : Q (t - q) = (Q t + q * q) - 2 * ((t - a) * q) := by
      show (t - q - a) * (t - q - a) + b * b = (((t - a) * (t - a) + b * b) + q * q) - 2 * ((t - a) * q)
      rw [hm, int_sub_sq (t - a) q]; omega
    have hQp : Q (t + q) = (Q t + q * q) + 2 * ((t - a) * q) := by
      show (t + q - a) * (t + q - a) + b * b = (((t - a) * (t - a) + b * b) + q * q) + 2 * ((t - a) * q)
      rw [hp, int_add_sq (t - a) q]; omega
    rw [hQm, hQp, int_diff_sq, int_add_sq (Q t) (q * q)]
    have hDD : (2 * ((t - a) * q)) * (2 * ((t - a) * q)) = 4 * (q * q * ((t - a) * (t - a))) := by
      calc (2 * ((t - a) * q)) * (2 * ((t - a) * q))
          = 2 * (((t - a) * q) * (2 * ((t - a) * q))) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (((t - a) * q) * ((t - a) * q))) := by
            rw [← Int.mul_assoc ((t - a) * q) 2, Int.mul_comm ((t - a) * q) 2, Int.mul_assoc]
        _ = 4 * (((t - a) * q) * ((t - a) * q)) := (Int.mul_assoc 2 2 _).symm
        _ = 4 * (q * q * ((t - a) * (t - a))) := by
            congr 1
            calc ((t - a) * q) * ((t - a) * q)
                = (t - a) * (q * ((t - a) * q)) := Int.mul_assoc _ _ _
              _ = (t - a) * ((t - a) * (q * q)) := by
                  rw [← Int.mul_assoc q (t - a) q, Int.mul_comm q (t - a), Int.mul_assoc]
              _ = ((t - a) * (t - a)) * (q * q) := (Int.mul_assoc _ _ _).symm
              _ = q * q * ((t - a) * (t - a)) := Int.mul_comm _ _
    have hQt : Q t * (q * q) = q * q * ((t - a) * (t - a)) + q * q * (b * b) := by
      show ((t - a) * (t - a) + b * b) * (q * q) = q * q * ((t - a) * (t - a)) + q * q * (b * b)
      rw [Int.mul_comm, Int.mul_add]
    have hR : q * q * (2 * ((t - a) * (t - a)) - 2 * (b * b) - q * q) =
        2 * (q * q * ((t - a) * (t - a))) - 2 * (q * q * (b * b)) - (q * q) * (q * q) := by
      rw [Int.mul_sub, Int.mul_sub]
      have e1 : q * q * (2 * ((t - a) * (t - a))) = 2 * (q * q * ((t - a) * (t - a))) := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) 2, Int.mul_assoc]
      have e2 : q * q * (2 * (b * b)) = 2 * (q * q * (b * b)) := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) 2, Int.mul_assoc]
      rw [e1, e2]
    rw [hDD, hQt, hR]; omega
  rw [hId]
  have ha_le : a ≤ q := by
    cases int_lt_or_ge q a with
    | inr hle => exact hle
    | inl hgt =>
        have hsq : q * q < a * a := Int.mul_lt_mul hgt (Int.le_of_lt hgt) hq (by omega)
        have hb2 : 0 ≤ b * b := int_sq_nonneg b
        omega
  have h1 : 0 ≤ (t - q) * (t - q) - q * q := by
    have htq : q ≤ t - q := by omega
    have hmul : q * q ≤ (t - q) * (t - q) := Int.mul_le_mul htq htq (Int.le_of_lt hq) (by omega)
    omega
  have h2 : 0 ≤ (q - a) * (t - q - a) := Int.mul_nonneg (by omega) (by omega)
  have h3 : 0 ≤ q * q - a * a - b * b := by omega
  have hDecomp : 2 * ((t - a) * (t - a)) - 2 * (b * b) - 2 * (q * q) =
      2 * ((t - q) * (t - q) - q * q) + 4 * ((q - a) * (t - q - a)) + 2 * (q * q - a * a - b * b) := by
    have eA := int_sub_sq t a
    have eB := int_sub_sq t q
    have eC : (q - a) * (t - q - a) = t * q - q * q - t * a + a * a := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub,
          Int.mul_comm q t, Int.mul_comm a t, Int.mul_comm q a]
      omega
    rw [eA, eB, eC]
    omega
  have hInner : q * q ≤ 2 * ((t - a) * (t - a)) - 2 * (b * b) - q * q := by omega
  have hfin := Int.mul_le_mul_of_nonneg_left hInner (int_sq_nonneg q)
  have hassoc : q * q * q * q = q * q * (q * q) := Int.mul_assoc (q * q) q q
  rw [hassoc]
  exact hfin

-- ============================================================================
-- THEOREM 3: Universal Odd-Cycle 2-Sum Reduced Positivity (ALL k ≥ 1, ALL t ≥ 2)
-- ============================================================================

theorem odd_cycle_2sum_reduced_welsh_all_k (k p q : Nat)
    (hk : 1 ≤ k) (hq : 1 ≤ q) (hp : 2 * q ≤ p) :
    (p + q) ^ 2 * ((p - q) ^ (2 * k) - q ^ (2 * k)) * ((p + q) ^ (2 * k) - q ^ (2 * k))
    < p * (p + 2 * q) * (p ^ (2 * k) - q ^ (2 * k)) ^ 2 := by
  have hpq : q ≤ p := by omega
  have hpPos : 0 < p := by omega
  have hqPos : 0 < q := by omega
  have hsubPos : q ≤ p - q := by omega
  have hCore : p ^ 4 < (p + q) ^ 2 * (2 * p ^ 2 - q ^ 2) := by
    have hq2p2 : q ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left hpq 2
    have hsp : (p + q) ^ 2 = p ^ 2 + 2 * p * q + q ^ 2 := nat_add_sq p q
    have h2pq : p ^ 2 ≤ 2 * p ^ 2 - q ^ 2 := by omega
    have h1 : (p ^ 2 + 2 * p * q) * p ^ 2 ≤ (p + q) ^ 2 * (2 * p ^ 2 - q ^ 2) :=
      Nat.mul_le_mul (by omega) h2pq
    have h2 : p ^ 4 < (p ^ 2 + 2 * p * q) * p ^ 2 := by
      rw [Nat.add_mul]
      have hp4 : p ^ 4 = p ^ 2 * p ^ 2 := by
        calc p ^ 4 = p ^ (2 + 2) := rfl
          _ = p ^ 2 * p ^ 2 := Nat.pow_add p 2 2
      have hpos : 0 < 2 * p * q * p ^ 2 :=
        Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hpPos) hqPos) (nat_pow_pos hpPos 2)
      omega
    exact Nat.lt_of_lt_of_le h2 h1
  have hDiffPow :
      p ^ (4 * (k - 1)) * (q ^ 2 * (2 * p ^ 2 - q ^ 2)) ≤ p ^ (4 * k) - (p ^ 2 - q ^ 2) ^ (2 * k) := by
    have hk_eq : 2 * k = 2 * (k - 1) + 2 := by omega
    have h4k : 4 * k = 4 * (k - 1) + 4 := by omega
    have hle1 : (p ^ 2 - q ^ 2) ^ (2 * (k - 1)) ≤ (p ^ 2) ^ (2 * (k - 1)) :=
      nat_pow_le_pow_left (Nat.sub_le (p ^ 2) (q ^ 2)) (2 * (k - 1))
    have hpow4 : (p ^ 2) ^ (2 * (k - 1)) = p ^ (4 * (k - 1)) := by
      rw [← Nat.pow_mul]; congr 1; omega
    rw [hpow4] at hle1
    have hle2 : (p ^ 2 - q ^ 2) ^ (2 * k) ≤ p ^ (4 * (k - 1)) * (p ^ 2 - q ^ 2) ^ 2 := by
      rw [hk_eq, Nat.pow_add]
      exact Nat.mul_le_mul_right _ hle1
    have hp4_split : p ^ (4 * k) = p ^ (4 * (k - 1)) * p ^ 4 := by
      rw [h4k, Nat.pow_add]
    have hq2p2 : q ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left hpq 2
    have hsq_diff : (p ^ 2 - q ^ 2) ^ 2 + q ^ 2 * (2 * p ^ 2 - q ^ 2) = p ^ 4 := by
      have hp4 : p ^ 4 = (p ^ 2) ^ 2 := by rw [← Nat.pow_mul]
      have hdecomp : p ^ 2 = (p ^ 2 - q ^ 2) + q ^ 2 := by omega
      have hsq : (p ^ 2) ^ 2 = (p ^ 2 - q ^ 2) ^ 2 + 2 * (p ^ 2 - q ^ 2) * q ^ 2 + (q ^ 2) ^ 2 := by
        calc (p ^ 2) ^ 2 = ((p ^ 2 - q ^ 2) + q ^ 2) ^ 2 := by rw [← hdecomp]
          _ = (p ^ 2 - q ^ 2) ^ 2 + 2 * (p ^ 2 - q ^ 2) * q ^ 2 + (q ^ 2) ^ 2 := nat_add_sq _ _
      have h2m : q ^ 2 * (2 * p ^ 2 - q ^ 2) = 2 * (p ^ 2 - q ^ 2) * q ^ 2 + (q ^ 2) ^ 2 := by
        have hval : 2 * p ^ 2 - q ^ 2 = 2 * (p ^ 2 - q ^ 2) + q ^ 2 := by omega
        rw [hval, Nat.mul_add, nat_sq (q ^ 2), Nat.mul_comm (q ^ 2) (2 * (p ^ 2 - q ^ 2))]
      omega
    have hmul : p ^ (4 * (k - 1)) * (p ^ 2 - q ^ 2) ^ 2 + p ^ (4 * (k - 1)) * (q ^ 2 * (2 * p ^ 2 - q ^ 2))
        = p ^ (4 * k) := by
      rw [← Nat.mul_add, hsq_diff, hp4_split]
    omega
  have hBig : p ^ (4 * k) * q ^ 2 < (p + q) ^ 2 * (p ^ (4 * k) - (p ^ 2 - q ^ 2) ^ (2 * k)) := by
    have hmul_pos : 0 < p ^ (4 * (k - 1)) * q ^ 2 :=
      Nat.mul_pos (nat_pow_pos hpPos _) (nat_pow_pos hqPos 2)
    have hstep1 := Nat.mul_lt_mul_of_pos_left hCore hmul_pos
    have hL : p ^ (4 * (k - 1)) * q ^ 2 * p ^ 4 = p ^ (4 * k) * q ^ 2 := by
      have h4k : 4 * k = 4 * (k - 1) + 4 := by omega
      calc p ^ (4 * (k - 1)) * q ^ 2 * p ^ 4
          = p ^ (4 * (k - 1)) * (q ^ 2 * p ^ 4) := Nat.mul_assoc _ _ _
        _ = p ^ (4 * (k - 1)) * (p ^ 4 * q ^ 2) := by rw [Nat.mul_comm (q ^ 2) (p ^ 4)]
        _ = (p ^ (4 * (k - 1)) * p ^ 4) * q ^ 2 := (Nat.mul_assoc _ _ _).symm
        _ = p ^ (4 * k) * q ^ 2 := by rw [← Nat.pow_add, ← h4k]
    have hR : p ^ (4 * (k - 1)) * q ^ 2 * ((p + q) ^ 2 * (2 * p ^ 2 - q ^ 2))
        = (p + q) ^ 2 * (p ^ (4 * (k - 1)) * (q ^ 2 * (2 * p ^ 2 - q ^ 2))) := by
      calc p ^ (4 * (k - 1)) * q ^ 2 * ((p + q) ^ 2 * (2 * p ^ 2 - q ^ 2))
          = (p ^ (4 * (k - 1)) * q ^ 2) * (p + q) ^ 2 * (2 * p ^ 2 - q ^ 2) := (Nat.mul_assoc _ _ _).symm
        _ = (p + q) ^ 2 * (p ^ (4 * (k - 1)) * q ^ 2) * (2 * p ^ 2 - q ^ 2) := by
            rw [Nat.mul_comm (p ^ (4 * (k - 1)) * q ^ 2)]
        _ = (p + q) ^ 2 * (p ^ (4 * (k - 1)) * q ^ 2 * (2 * p ^ 2 - q ^ 2)) := Nat.mul_assoc _ _ _
        _ = (p + q) ^ 2 * (p ^ (4 * (k - 1)) * (q ^ 2 * (2 * p ^ 2 - q ^ 2))) := by
            rw [Nat.mul_assoc (p ^ (4 * (k - 1)))]
    rw [hL, hR] at hstep1
    exact Nat.lt_of_lt_of_le hstep1 (Nat.mul_le_mul_left _ hDiffPow)
  have hConv := even_power_convex hpq k
  have hProdEq : (p - q) ^ (2 * k) * (p + q) ^ (2 * k) = (p ^ 2 - q ^ 2) ^ (2 * k) := by
    rw [← Nat.mul_pow, nat_diff_sq hpq]
  have hPq : q ^ (2 * k) ≤ p ^ (2 * k) := nat_pow_le_pow_left hpq (2 * k)
  have hMq : q ^ (2 * k) ≤ (p - q) ^ (2 * k) := nat_pow_le_pow_left hsubPos (2 * k)
  have hPp : q ^ (2 * k) ≤ (p + q) ^ (2 * k) := nat_pow_le_pow_left (by omega) (2 * k)
  have hH_le : (p ^ (2 * k) - q ^ (2 * k)) ^ 2 ≤ p ^ (4 * k) := by
    have h1 := nat_pow_le_pow_left (Nat.sub_le (p ^ (2 * k)) (q ^ (2 * k))) 2
    have h2 : (p ^ (2 * k)) ^ 2 = p ^ (4 * k) := by rw [← Nat.pow_mul]; congr 1; omega
    omega
  have hWelsh : ((p - q) ^ (2 * k) - q ^ (2 * k)) * ((p + q) ^ (2 * k) - q ^ (2 * k))
      + (p ^ (4 * k) - (p ^ 2 - q ^ 2) ^ (2 * k)) ≤ (p ^ (2 * k) - q ^ (2 * k)) ^ 2 := by
    -- Avoid let-binding opacity in omega by quantifying over X, M, N, Q!
    have aux : ∀ X M N Q : Nat,
        p ^ (2 * k) = X + Q → (p - q) ^ (2 * k) = M + Q → (p + q) ^ (2 * k) = N + Q →
        M * N + (p ^ (4 * k) - (p ^ 2 - q ^ 2) ^ (2 * k)) ≤ X ^ 2 := by
      intro X M N Q hX hM hN
      have hP4 : (X + Q) ^ 2 = p ^ (4 * k) := by
        rw [← hX, ← Nat.pow_mul]; congr 1; omega
      have hA_sq : X ^ 2 + 2 * (X + Q) * Q = p ^ (4 * k) + Q ^ 2 := by
        have h1 : (X + Q) ^ 2 = X ^ 2 + 2 * X * Q + Q ^ 2 := nat_add_sq X Q
        have h2 : 2 * (X + Q) * Q = 2 * X * Q + 2 * Q ^ 2 := by
          rw [Nat.mul_add, Nat.add_mul, Nat.mul_assoc 2 Q Q, ← nat_sq Q]
        omega
      have hB_prod : M * N + (N + Q + (M + Q)) * Q = (p ^ 2 - q ^ 2) ^ (2 * k) + Q ^ 2 := by
        have hPQ : (M + Q) * (N + Q) = (p ^ 2 - q ^ 2) ^ (2 * k) := by rw [← hM, ← hN, hProdEq]
        have h1 : (M + Q) * (N + Q) = M * N + M * Q + Q * N + Q ^ 2 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, nat_sq Q]; omega
        have h2 : (N + Q + (M + Q)) * Q = N * Q + Q ^ 2 + M * Q + Q ^ 2 := by
          rw [Nat.add_mul, Nat.add_mul, Nat.add_mul, nat_sq Q]; omega
        have h3 : Q * N = N * Q := Nat.mul_comm Q N
        omega
      have hConvMul : 2 * (X + Q) * Q ≤ (N + Q + (M + Q)) * Q := by
        rw [← hX, ← hM, ← hN]
        exact Nat.mul_le_mul_right Q hConv
      have hSubLe : (p ^ 2 - q ^ 2) ^ (2 * k) ≤ p ^ (4 * k) := by
        have h1 := nat_pow_le_pow_left (Nat.sub_le (p ^ 2) (q ^ 2)) (2 * k)
        have h2 : (p ^ 2) ^ (2 * k) = p ^ (4 * k) := by rw [← Nat.pow_mul]; congr 1; omega
        omega
      omega
    exact aux (p ^ (2 * k) - q ^ (2 * k)) ((p - q) ^ (2 * k) - q ^ (2 * k))
              ((p + q) ^ (2 * k) - q ^ (2 * k)) (q ^ (2 * k))
              (by omega) (by omega) (by omega)
  have hStep := Nat.mul_le_mul_left ((p + q) ^ 2) hWelsh
  rw [Nat.mul_add] at hStep
  have hSplitSq : (p + q) ^ 2 = p * (p + 2 * q) + q ^ 2 := by
    rw [nat_add_sq p q, nat_sq p, Nat.mul_add]
    have h2q : p * (2 * q) = 2 * p * q := by
      rw [Nat.mul_comm p (2 * q), Nat.mul_assoc, Nat.mul_comm q p, ← Nat.mul_assoc]
    omega
  rw [hSplitSq] at hStep
  have hDist : (p * (p + 2 * q) + q ^ 2) * (p ^ (2 * k) - q ^ (2 * k)) ^ 2 =
      p * (p + 2 * q) * (p ^ (2 * k) - q ^ (2 * k)) ^ 2 + q ^ 2 * (p ^ (2 * k) - q ^ (2 * k)) ^ 2 :=
    Nat.add_mul _ _ _
  rw [hDist, ← hSplitSq, ← Nat.mul_assoc] at hStep
  have hQ2H : q ^ 2 * (p ^ (2 * k) - q ^ (2 * k)) ^ 2 ≤ p ^ (4 * k) * q ^ 2 := by
    rw [Nat.mul_comm (q ^ 2)]
    exact Nat.mul_le_mul_right _ hH_le
  omega

-- ============================================================================
-- THEOREM 4: Golden-Ratio Uniform Cycle Threshold φ^2 = (3 + √5) / 2
-- ============================================================================

private theorem golden_regime_b_core {p q : Nat} (hq : 1 ≤ q) (hp : 2 * q ≤ p) :
    ∀ m : Nat, 1 ≤ m →
      (p ^ 2 - q ^ 2) ^ m + q ^ m * ((p + q) ^ m + (p - q) ^ m)
      < p ^ (2 * m) + 2 * (p * q) ^ m
  | 0, hm => absurd hm (by omega)
  | 1, _ => by
      have hqPos : 0 < q := by omega
      have hq2 : 0 < q ^ 2 := nat_pow_pos hqPos 2
      have hpq : q ≤ p := by omega
      have h1 : (p + q) + (p - q) = 2 * p := by omega
      have h2 : q ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left hpq 2
      have h3 : q * (2 * p) = 2 * (p * q) := by
        rw [Nat.mul_comm q (2 * p), Nat.mul_assoc]
      simpa [Nat.pow_one, h1, h3] using
        (show (p ^ 2 - q ^ 2) + 2 * (p * q) < p ^ 2 + 2 * (p * q) by omega)
  | n + 2, _ => by
      have ih := golden_regime_b_core hq hp (n + 1) (by omega)
      -- Keep m as an explicit parameter via `suffices` so omega sees identical atoms!
      suffices ∀ m : Nat, 1 ≤ m →
          (p ^ 2 - q ^ 2) ^ m + q ^ m * ((p + q) ^ m + (p - q) ^ m) < p ^ (2 * m) + 2 * (p * q) ^ m →
          (p ^ 2 - q ^ 2) ^ (m + 1) + q ^ (m + 1) * ((p + q) ^ (m + 1) + (p - q) ^ (m + 1))
          < p ^ (2 * (m + 1)) + 2 * (p * q) ^ (m + 1) from
        this (n + 1) (by omega) ih
      intro m _ him
      have hpq : q ≤ p := by omega
      have hqPos : 0 < q := by omega
      have hpPos : 0 < p := by omega
      have hBase : q * (p + q) ≤ p ^ 2 - q ^ 2 := by
        rw [← nat_diff_sq hpq]
        exact Nat.mul_le_mul_right (p + q) (by omega)
      have hBasePow : q ^ m * (p + q) ^ m ≤ (p ^ 2 - q ^ 2) ^ m := by
        rw [← Nat.mul_pow]
        exact nat_pow_le_pow_left hBase m
      have hRecE :
          q ^ (m + 1) * ((p + q) ^ (m + 1) + (p - q) ^ (m + 1)) + q ^ (m + 2) * (p - q) ^ m
          = p * q * (q ^ m * ((p + q) ^ m + (p - q) ^ m)) + q ^ (m + 2) * (p + q) ^ m := by
        have h1 : (p + q) ^ (m + 1) = (p + q) ^ m * p + (p + q) ^ m * q := by
          rw [Nat.pow_succ, Nat.mul_add]
        have h2 : (p - q) ^ (m + 1) + (p - q) ^ m * q = (p - q) ^ m * p := by
          have hde : p = (p - q) + q := by omega
          rw [Nat.pow_succ, ← Nat.mul_add, ← hde]
        have hqm1 : q ^ (m + 1) = q ^ m * q := Nat.pow_succ q m
        have hqm2 : q ^ (m + 2) = q ^ (m + 1) * q := Nat.pow_succ q (m + 1)
        calc q ^ (m + 1) * ((p + q) ^ (m + 1) + (p - q) ^ (m + 1)) + q ^ (m + 2) * (p - q) ^ m
            = q ^ (m + 1) * ((p + q) ^ (m + 1) + (p - q) ^ (m + 1) + q * (p - q) ^ m) := by
                rw [hqm2, Nat.mul_assoc, ← Nat.mul_add, Nat.add_assoc]
          _ = q ^ (m + 1) * (((p + q) ^ m * p + (p + q) ^ m * q) + (p - q) ^ m * p) := by
                rw [h1, Nat.mul_comm q ((p - q) ^ m), Nat.add_assoc ((p + q) ^ m * p + (p + q) ^ m * q), h2]
          _ = q ^ (m + 1) * (((p + q) ^ m + (p - q) ^ m) * p) + q ^ (m + 2) * (p + q) ^ m := by
                have hA : (p + q) ^ m * p + (p + q) ^ m * q + (p - q) ^ m * p =
                    ((p + q) ^ m + (p - q) ^ m) * p + q * (p + q) ^ m := by
                  rw [Nat.add_mul, Nat.mul_comm ((p + q) ^ m) q]; omega
                rw [hA, Nat.mul_add, ← Nat.mul_assoc (q ^ (m + 1)) q, ← hqm2]
          _ = p * q * (q ^ m * ((p + q) ^ m + (p - q) ^ m)) + q ^ (m + 2) * (p + q) ^ m := by
                congr 1
                rw [hqm1]
                calc q ^ m * q * (((p + q) ^ m + (p - q) ^ m) * p)
                    = q ^ m * (q * (p * ((p + q) ^ m + (p - q) ^ m))) := by
                        rw [Nat.mul_assoc, Nat.mul_comm ((p + q) ^ m + (p - q) ^ m) p]
                  _ = q ^ m * ((p * q) * ((p + q) ^ m + (p - q) ^ m)) := by
                        rw [← Nat.mul_assoc q p, Nat.mul_comm q p]
                  _ = (p * q) * (q ^ m * ((p + q) ^ m + (p - q) ^ m)) := by
                        rw [← Nat.mul_assoc, Nat.mul_comm (q ^ m) (p * q), Nat.mul_assoc]
      have hRecB :
          (p ^ 2 - q ^ 2) ^ (m + 1) + q ^ 2 * (p ^ 2 - q ^ 2) ^ m = p ^ 2 * (p ^ 2 - q ^ 2) ^ m := by
        have hq2p2 : q ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left hpq 2
        rw [Nat.pow_succ, Nat.mul_comm _ (p ^ 2 - q ^ 2), ← Nat.add_mul]
        have : (p ^ 2 - q ^ 2) + q ^ 2 = p ^ 2 := by omega
        rw [this]
      have hpqPos : 0 < p * q := Nat.mul_pos hpPos hqPos
      have hih_mul := Nat.mul_lt_mul_of_pos_left him hpqPos
      rw [Nat.mul_add (p * q), Nat.mul_add (p * q)] at hih_mul
      have hpq_le_p2 : p * q ≤ p ^ 2 := by
        rw [nat_sq]; exact Nat.mul_le_mul_left p hpq
      have hSubPow : (p ^ 2 - q ^ 2) ^ m ≤ p ^ (2 * m) := by
        have h1 := nat_pow_le_pow_left (Nat.sub_le (p ^ 2) (q ^ 2)) m
        have h2 : (p ^ 2) ^ m = p ^ (2 * m) := (Nat.pow_mul p 2 m).symm
        omega
      have hExtra : (p ^ 2 - p * q) * (p ^ 2 - q ^ 2) ^ m ≤ (p ^ 2 - p * q) * p ^ (2 * m) :=
        Nat.mul_le_mul_left _ hSubPow
      have hMulP2_L : p * q * (p ^ 2 - q ^ 2) ^ m + (p ^ 2 - p * q) * (p ^ 2 - q ^ 2) ^ m
          = p ^ 2 * (p ^ 2 - q ^ 2) ^ m := by
        rw [← Nat.add_mul]; congr 1; omega
      have hMulP2_R : p * q * p ^ (2 * m) + (p ^ 2 - p * q) * p ^ (2 * m) = p ^ (2 * (m + 1)) := by
        rw [← Nat.add_mul]
        have h1 : p * q + (p ^ 2 - p * q) = p ^ 2 := by omega
        rw [h1, ← Nat.pow_add]; congr 1; omega
      have h2pq : p * q * (2 * (p * q) ^ m) = 2 * (p * q) ^ (m + 1) := by
        rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_comm (p * q) 2, Nat.mul_assoc 2, Nat.mul_comm (p * q) ((p * q) ^ m)]
      have hQ2Base : q ^ (m + 2) * (p + q) ^ m ≤ q ^ 2 * (p ^ 2 - q ^ 2) ^ m := by
        have hqsplit : q ^ (m + 2) = q ^ 2 * q ^ m := by
          rw [← Nat.pow_add]; congr 1; omega
        rw [hqsplit, Nat.mul_assoc]
        exact Nat.mul_le_mul_left (q ^ 2) hBasePow
      omega

/-- Exact Int factorization p^5 - q*(p-q)*(p+q)^3 = (p^2 - p*q - q^2)*(p^3 - p*q^2 - q^3),
    verified cleanly via polynomial list multiplication (`rfl`)! -/
private theorem golden_quintic_factorization (p q : Int) :
    p ^ 5 - q * (p - q) * (p + q) ^ 3 =
    (p ^ 2 - p * q - q ^ 2) * (p ^ 3 - p * q ^ 2 - q ^ 3) := by
  have hL : evalDeg (polyMul [(-1 : Int), 1] (polyPow [1, 1] 3)) 4 p q = (p - q) * (p + q) ^ 3 := by
    rw [evalDeg_mul [(-1 : Int), 1] (polyPow [1, 1] 3) 1 3 p q (by simp) (polyPow_lin_len 1 1 3)]
    rw [evalDeg_polyPow_lin 1 1 p q 3]
    have h1 : evalDeg [(-1 : Int), 1] 1 p q = p - q := by
      simp [evalDeg, evalDegAux, Int.pow_one]; omega
    have h2 : (1 : Int) * q + 1 * p = p + q := by omega
    rw [h1, h2]
  have hR' : evalDeg (polyMul [(-1 : Int), -1, 1] [(-1 : Int), -1, 0, 1]) 5 p q =
      (p ^ 2 - p * q - q ^ 2) * (p ^ 3 - p * q ^ 2 - q ^ 3) := by
    rw [evalDeg_mul [(-1 : Int), -1, 1] [(-1 : Int), -1, 0, 1] 2 3 p q (by simp) (by simp)]
    have h1 : evalDeg [(-1 : Int), -1, 1] 2 p q = p ^ 2 - p * q - q ^ 2 := by
      simp [evalDeg, evalDegAux, Int.pow_succ, Int.pow_zero, Int.one_mul, Int.neg_mul]; omega
    have h2 : evalDeg [(-1 : Int), -1, 0, 1] 3 p q = p ^ 3 - p * q ^ 2 - q ^ 3 := by
      simp [evalDeg, evalDegAux, Int.pow_succ, Int.pow_zero, Int.one_mul, Int.neg_mul]; omega
    rw [h1, h2]
  have hCoef1 : polyMul [(-1 : Int), 1] (polyPow [1, 1] 3) = [-1, -2, 0, 2, 1] := rfl
  have hCoef2 : polyMul [(-1 : Int), -1, 1] [(-1 : Int), -1, 0, 1] = [1, 2, 0, -2, -1, 1] := rfl
  rw [hCoef1] at hL
  rw [hCoef2] at hR'
  have hassoc : q * (p - q) * (p + q) ^ 3 = q * ((p - q) * (p + q) ^ 3) := Int.mul_assoc _ _ _
  rw [hassoc, ← hL, ← hR']
  simp only [evalDeg, evalDegAux]
  simp only [show (4 - 1 : Nat) = 3 from rfl, show (3 - 1 : Nat) = 2 from rfl,
             show (2 - 1 : Nat) = 1 from rfl, show (1 - 1 : Nat) = 0 from rfl,
             show (5 - 1 : Nat) = 4 from rfl]
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one,
             Int.zero_mul, Int.zero_add, Int.add_zero, Int.neg_mul]
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  have c1 : q * -(q * q * q * q) = -(q * q * q * q * q) := by
    rw [Int.mul_neg, Int.mul_comm q]
  have c2 : q * -(2 * p * (q * q * q)) = -(2 * p * (q * q * q * q)) := by
    rw [Int.mul_neg]; congr 1
    rw [Int.mul_comm q, Int.mul_assoc (2 * p)]
  have c3 : q * (2 * (p * p * p) * q) = 2 * (p * p * p) * (q * q) := by
    rw [Int.mul_comm q, Int.mul_assoc (2 * (p * p * p))]
  have c4 : q * (p * p * p * p) = p * p * p * p * q := Int.mul_comm _ _
  rw [c1, c2, c3, c4]
  omega

/-- THEOREM 4 (Golden-Ratio Sharp Uniform Cycle Threshold φ^2 = (3 + √5)/2):
    For EVERY n ≥ 3 and EVERY rational t = p/q ≥ φ (q ≥ 1, p^2 ≥ p*q + q^2),
      ((p - q)^n + (p - q) * q^(n-1)) * ((p + q)^n + (p + q) * q^(n-1)) < (p^n + p * q^(n-1))^2. -/
theorem golden_ratio_even_cycle_upper_bound_all_n (n p q : Nat)
    (hn : 3 ≤ n) (hq : 1 ≤ q) (hphi : p * q + q ^ 2 ≤ p ^ 2) :
    ((p - q) ^ n + (p - q) * q ^ (n - 1)) * ((p + q) ^ n + (p + q) * q ^ (n - 1))
    < (p ^ n + p * q ^ (n - 1)) ^ 2 := by
  have hqPos : 0 < q := by omega
  have hpq : q < p := by
    cases Nat.lt_or_ge q p with
    | inl h => exact h
    | inr hle =>
        have hp2 : p ^ 2 ≤ q ^ 2 := nat_pow_le_pow_left hle 2
        have hq2Pos : 0 < q ^ 2 := nat_pow_pos hqPos 2
        cases p with
        | zero =>
            have h0 : 0 * q + q ^ 2 = q ^ 2 := by rw [Nat.zero_mul, Nat.zero_add]
            have h02 : (0 : Nat) ^ 2 = 0 := rfl
            omega
        | succ p' =>
            have : 0 < (p' + 1) * q := Nat.mul_pos (Nat.zero_lt_succ p') hqPos
            omega
  have hpPos : 0 < p := by omega
  cases Nat.le_total p (2 * q) with
  | inl hRegime =>
    -- REGIME A: φ ≤ t ≤ 2 (p ≤ 2*q)
    have hLeft : (p - q) ^ n + (p - q) * q ^ (n - 1) ≤ p * (p - q) * q ^ (n - 2) := by
      have hsub_le_q : p - q ≤ q := by omega
      have hpow_le : (p - q) ^ n ≤ (p - q) ^ 2 * q ^ (n - 2) := by
        have hn_eq : n = 2 + (n - 2) := by omega
        calc (p - q) ^ n = (p - q) ^ (2 + (n - 2)) := by rw [← hn_eq]
          _ = (p - q) ^ 2 * (p - q) ^ (n - 2) := Nat.pow_add _ _ _
          _ ≤ (p - q) ^ 2 * q ^ (n - 2) := Nat.mul_le_mul_left _ (nat_pow_le_pow_left hsub_le_q _)
      have hq_split : q ^ (n - 1) = q * q ^ (n - 2) := by
        have h : (n - 2) + 1 = n - 1 := by omega
        rw [← h, Nat.pow_succ, Nat.mul_comm]
      have hRHS_eq : p * (p - q) * q ^ (n - 2) = (p - q) ^ 2 * q ^ (n - 2) + (p - q) * q ^ (n - 1) := by
        rw [hq_split]
        have hde : p = (p - q) + q := by omega
        calc p * (p - q) * q ^ (n - 2)
            = ((p - q) + q) * (p - q) * q ^ (n - 2) := by rw [← hde]
          _ = ((p - q) * (p - q) + q * (p - q)) * q ^ (n - 2) := by rw [Nat.add_mul]
          _ = (p - q) ^ 2 * q ^ (n - 2) + (p - q) * (q * q ^ (n - 2)) := by
              rw [← nat_sq, Nat.add_mul, Nat.mul_comm q (p - q), Nat.mul_assoc]
      omega
    have hBase3 : q * (p - q) * (p + q) ^ 3 ≤ p ^ 5 := by
      have hId := golden_quintic_factorization (p : Int) (q : Int)
      have hfac1 : 0 ≤ (p : Int) ^ 2 - p * q - q ^ 2 := by
        have : ((p * q + q ^ 2 : Nat) : Int) ≤ ((p ^ 2 : Nat) : Int) := Int.ofNat_le.mpr hphi
        simp only [Int.natCast_add, Int.natCast_mul, Int.natCast_pow] at this
        omega
      have hfac2 : 0 ≤ (p : Int) ^ 3 - p * q ^ 2 - q ^ 3 := by
        have hstep1 : p * (p * q + q ^ 2) ≤ p * p ^ 2 := Nat.mul_le_mul_left p hphi
        have hstep2 : (p * q + q ^ 2) * q ≤ p ^ 2 * q := Nat.mul_le_mul_right q hphi
        have h3 : p * q ^ 2 + q ^ 3 ≤ p ^ 3 := by
          have hp3 : p * p ^ 2 = p ^ 3 := by rw [Nat.mul_comm, ← Nat.pow_succ]
          have hq3 : q ^ 2 * q = q ^ 3 := (Nat.pow_succ q 2).symm
          have h1 : p * (p * q + q ^ 2) = p ^ 2 * q + p * q ^ 2 := by
            rw [Nat.mul_add, ← Nat.mul_assoc, ← nat_sq p]
          have h2 : (p * q + q ^ 2) * q = p * q ^ 2 + q ^ 3 := by
            rw [Nat.add_mul, Nat.mul_assoc, ← nat_sq q, hq3]
          omega
        have : ((p * q ^ 2 + q ^ 3 : Nat) : Int) ≤ ((p ^ 3 : Nat) : Int) := Int.ofNat_le.mpr h3
        simp only [Int.natCast_add, Int.natCast_mul, Int.natCast_pow] at this
        omega
      have hnonneg : 0 ≤ (p : Int) ^ 5 - (q : Int) * ((p : Int) - q) * ((p : Int) + q) ^ 3 := by
        rw [hId]; exact Int.mul_nonneg hfac1 hfac2
      have hInt : ((q * (p - q) * (p + q) ^ 3 : Nat) : Int) ≤ ((p ^ 5 : Nat) : Int) := by
        have hsubInt : ((p - q : Nat) : Int) = (p : Int) - q := Int.ofNat_sub (Nat.le_of_lt hpq)
        simp only [Int.natCast_mul, Int.natCast_pow, Int.natCast_add, hsubInt]
        omega
      exact Int.ofNat_le.mp hInt
    have hMainPow : p * (p - q) * q ^ (n - 2) * (p + q) ^ n ≤ p ^ (2 * n) := by
      have hstep : ∀ k : Nat, q * (p - q) * q ^ k * (p + q) ^ (k + 3) ≤ p ^ (2 * k + 5) := by
        intro k
        induction k with
        | zero => simpa [Nat.pow_zero, Nat.mul_one] using hBase3
        | succ k ih =>
            have hstep_phi : q * (p + q) ≤ p ^ 2 := by
              rw [Nat.mul_add, Nat.mul_comm q p, ← nat_sq q]; exact hphi
            have hmul := Nat.mul_le_mul ih hstep_phi
            have hL : q * (p - q) * q ^ k * (p + q) ^ (k + 3) * (q * (p + q))
                = q * (p - q) * q ^ (k + 1) * (p + q) ^ (k + 1 + 3) := by
              have hk4 : k + 1 + 3 = (k + 3) + 1 := by omega
              rw [hk4, Nat.pow_succ q k, Nat.pow_succ (p + q) (k + 3)]
              calc q * (p - q) * q ^ k * (p + q) ^ (k + 3) * (q * (p + q))
                  = q * (p - q) * q ^ k * ((p + q) ^ (k + 3) * (q * (p + q))) := Nat.mul_assoc _ _ _
                _ = q * (p - q) * q ^ k * (q * ((p + q) ^ (k + 3) * (p + q))) := by
                    rw [← Nat.mul_assoc ((p + q) ^ (k + 3)) q, Nat.mul_comm ((p + q) ^ (k + 3)) q,
                        Nat.mul_assoc q ((p + q) ^ (k + 3)) (p + q)]
                _ = q * (p - q) * (q ^ k * q) * ((p + q) ^ (k + 3) * (p + q)) := by
                    rw [← Nat.mul_assoc (q * (p - q) * q ^ k) q, Nat.mul_assoc (q * (p - q)) (q ^ k) q]
            have hR : p ^ (2 * k + 5) * p ^ 2 = p ^ (2 * (k + 1) + 5) := by
              rw [← Nat.pow_add]
              exact congrArg (p ^ ·) (by omega)
            rw [hL, hR] at hmul
            exact hmul
      have hinst := hstep (n - 3)
      clear hstep
      have hn3 : n - 3 + 3 = n := by omega
      have h2n : 2 * (n - 3) + 5 = 2 * n - 1 := by omega
      rw [hn3, h2n] at hinst
      have hmulP := Nat.mul_le_mul_left p hinst
      have hL : p * (q * (p - q) * q ^ (n - 3) * (p + q) ^ n) = p * (p - q) * q ^ (n - 2) * (p + q) ^ n := by
        have hq2 : q * q ^ (n - 3) = q ^ (n - 2) := by
          have : (n - 3) + 1 = n - 2 := by omega
          rw [← this, Nat.pow_succ, Nat.mul_comm]
        calc p * (q * (p - q) * q ^ (n - 3) * (p + q) ^ n)
            = p * ((p - q) * (q * q ^ (n - 3)) * (p + q) ^ n) := by
                congr 1; congr 1; rw [Nat.mul_comm q (p - q), Nat.mul_assoc]
          _ = p * (p - q) * q ^ (n - 2) * (p + q) ^ n := by
                rw [hq2, ← Nat.mul_assoc p, ← Nat.mul_assoc p]
      have hR : p * p ^ (2 * n - 1) = p ^ (2 * n) := nat_mul_pow_pred p (2 * n) (by omega)
      rw [hL, hR] at hmulP
      exact hmulP
    have hTail : p * (p - q) * q ^ (n - 2) * ((p + q) * q ^ (n - 1))
        < 2 * p ^ (n + 1) * q ^ (n - 1) + p ^ 2 * q ^ (2 * (n - 1)) := by
      have hdiff_lt : (p - q) * (p + q) < p ^ 2 := by
        rw [nat_diff_sq (Nat.le_of_lt hpq)]
        have hq2 : 0 < q ^ 2 := nat_pow_pos hqPos 2
        have hp2 : q ^ 2 ≤ p ^ 2 := nat_pow_le_pow_left (Nat.le_of_lt hpq) 2
        omega
      have hq_le_p : q ^ (n - 2) ≤ p ^ (n - 2) := nat_pow_le_pow_left (Nat.le_of_lt hpq) (n - 2)
      have hstep1 : p * ((p - q) * (p + q)) < p * p ^ 2 := Nat.mul_lt_mul_of_pos_left hdiff_lt hpPos
      have hstep2 : p * ((p - q) * (p + q)) * q ^ (n - 2) < p * p ^ 2 * p ^ (n - 2) :=
        Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ hq_le_p)
          (Nat.mul_lt_mul_of_pos_right hstep1 (nat_pow_pos hpPos _))
      have hstep3 := Nat.mul_lt_mul_of_pos_right hstep2 (nat_pow_pos hqPos (n - 1))
      have hL : p * (p - q) * q ^ (n - 2) * ((p + q) * q ^ (n - 1))
          = p * ((p - q) * (p + q)) * q ^ (n - 2) * q ^ (n - 1) := by
        calc p * (p - q) * q ^ (n - 2) * ((p + q) * q ^ (n - 1))
            = p * (p - q) * (q ^ (n - 2) * (p + q)) * q ^ (n - 1) := by
                rw [← Nat.mul_assoc, Nat.mul_assoc (p * (p - q))]
          _ = p * (p - q) * ((p + q) * q ^ (n - 2)) * q ^ (n - 1) := by
                rw [Nat.mul_comm (q ^ (n - 2)) (p + q)]
          _ = p * ((p - q) * (p + q)) * q ^ (n - 2) * q ^ (n - 1) := by
                rw [← Nat.mul_assoc (p * (p - q)), Nat.mul_assoc p (p - q) (p + q)]
      have hR : p * p ^ 2 * p ^ (n - 2) = p ^ (n + 1) := by
        have h1 : p * p ^ 2 = p ^ 3 := by rw [Nat.mul_comm, ← Nat.pow_succ]
        rw [h1, ← Nat.pow_add]; congr 1; omega
      have hStep4 : p ^ (n + 1) * q ^ (n - 1) ≤ 2 * p ^ (n + 1) * q ^ (n - 1) := by
        rw [Nat.two_mul, Nat.add_mul]; omega
      rw [hL]; rw [hR] at hstep3; omega
    have hProdLe := Nat.mul_le_mul_right ((p + q) ^ n + (p + q) * q ^ (n - 1)) hLeft
    rw [Nat.mul_add (p * (p - q) * q ^ (n - 2))] at hProdLe
    have hRHS_exp : (p ^ n + p * q ^ (n - 1)) ^ 2 =
        p ^ (2 * n) + 2 * p ^ (n + 1) * q ^ (n - 1) + p ^ 2 * q ^ (2 * (n - 1)) := by
      rw [nat_add_sq (p ^ n) (p * q ^ (n - 1))]
      have e1 : (p ^ n) ^ 2 = p ^ (2 * n) := by rw [← Nat.pow_mul, Nat.mul_comm n 2]
      have e2 : 2 * p ^ n * (p * q ^ (n - 1)) = 2 * p ^ (n + 1) * q ^ (n - 1) := by
        rw [Nat.pow_succ, ← Nat.mul_assoc (2 * p ^ n) p, Nat.mul_assoc 2 (p ^ n) p]
      have e3 : (p * q ^ (n - 1)) ^ 2 = p ^ 2 * q ^ (2 * (n - 1)) := by
        rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm (n - 1) 2]
      rw [e1, e2, e3]
    omega
  | inr hp2q =>
    -- REGIME B: t ≥ 2 (2*q ≤ p)
    suffices ∀ m : Nat, m = n - 1 →
        ((p - q) ^ n + (p - q) * q ^ (n - 1)) * ((p + q) ^ n + (p + q) * q ^ (n - 1))
        < (p ^ n + p * q ^ (n - 1)) ^ 2 from this (n - 1) rfl
    intro m hmEq
    have hm : 1 ≤ m := by omega
    have hCore := golden_regime_b_core hq hp2q m hm
    have hHplus : ((p - q) ^ m + q ^ m) * ((p + q) ^ m + q ^ m) < (p ^ m + q ^ m) ^ 2 := by
      have hProd : (p - q) ^ m * (p + q) ^ m = (p ^ 2 - q ^ 2) ^ m := by
        rw [← Nat.mul_pow, nat_diff_sq (Nat.le_of_lt hpq)]
      have hL : ((p - q) ^ m + q ^ m) * ((p + q) ^ m + q ^ m)
          = (p ^ 2 - q ^ 2) ^ m + q ^ m * ((p + q) ^ m + (p - q) ^ m) + q ^ m * q ^ m := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, hProd, Nat.mul_add, Nat.mul_comm ((p - q) ^ m) (q ^ m)]
        omega
      have hR : (p ^ m + q ^ m) ^ 2 = p ^ (2 * m) + 2 * (p * q) ^ m + q ^ m * q ^ m := by
        rw [nat_add_sq (p ^ m) (q ^ m), nat_sq (q ^ m)]
        have e1 : (p ^ m) ^ 2 = p ^ (2 * m) := by rw [← Nat.pow_mul, Nat.mul_comm m 2]
        have e2 : 2 * p ^ m * q ^ m = 2 * (p * q) ^ m := by rw [Nat.mul_assoc, ← Nat.mul_pow]
        rw [e1, e2]
      omega
    have hdiff_le : (p - q) * (p + q) ≤ p ^ 2 := by
      rw [nat_diff_sq (Nat.le_of_lt hpq)]; exact Nat.sub_le _ _
    have hfin := Nat.lt_of_le_of_lt
      (Nat.mul_le_mul_right _ hdiff_le)
      (Nat.mul_lt_mul_of_pos_left hHplus (nat_pow_pos hpPos 2))
    have hL_eq : ((p - q) ^ n + (p - q) * q ^ (n - 1)) * ((p + q) ^ n + (p + q) * q ^ (n - 1))
        = (p - q) * (p + q) * (((p - q) ^ m + q ^ m) * ((p + q) ^ m + q ^ m)) := by
      rw [← hmEq]
      have h1 : (p - q) ^ n + (p - q) * q ^ m = (p - q) * ((p - q) ^ m + q ^ m) := by
        rw [Nat.mul_add, hmEq, nat_mul_pow_pred (p - q) n (by omega)]
      have h2 : (p + q) ^ n + (p + q) * q ^ m = (p + q) * ((p + q) ^ m + q ^ m) := by
        rw [Nat.mul_add, hmEq, nat_mul_pow_pred (p + q) n (by omega)]
      rw [h1, h2]
      calc (p - q) * ((p - q) ^ m + q ^ m) * ((p + q) * ((p + q) ^ m + q ^ m))
          = (p - q) * (((p - q) ^ m + q ^ m) * ((p + q) * ((p + q) ^ m + q ^ m))) := Nat.mul_assoc _ _ _
        _ = (p - q) * ((p + q) * (((p - q) ^ m + q ^ m) * ((p + q) ^ m + q ^ m))) := by
            rw [← Nat.mul_assoc ((p - q) ^ m + q ^ m) (p + q),
                Nat.mul_comm ((p - q) ^ m + q ^ m) (p + q), Nat.mul_assoc]
        _ = (p - q) * (p + q) * (((p - q) ^ m + q ^ m) * ((p + q) ^ m + q ^ m)) := (Nat.mul_assoc _ _ _).symm
    have hR_eq : (p ^ n + p * q ^ (n - 1)) ^ 2 = p ^ 2 * (p ^ m + q ^ m) ^ 2 := by
      rw [← hmEq]
      have h1 : p ^ n + p * q ^ m = p * (p ^ m + q ^ m) := by
        rw [Nat.mul_add, hmEq, nat_mul_pow_pred p n (by omega)]
      rw [h1, Nat.mul_pow]
    rw [hL_eq, hR_eq]
    exact hfin

-- ============================================================================
-- THEOREM 5: Generalized Wheels W_n^(m) = C_n + K_m & C_6 + K_8 Phase Transition
-- ============================================================================

private def H8_coeffs : List Int :=
  [120, -560, -1466, 2290, 13996, 29015, 36891, 31506, 18230, 6995, 1695, 234, 14]

private def check_c6_km_fail (m : Nat) : Bool :=
  decide ((5 * m + 11) * 16 * (6 ^ 6 + 6 * 5 ^ 5) ^ 2 <
          (5 * m + 16) * 11 * (1 + 5 ^ 5) * (11 ^ 6 + 11 * 5 ^ 5))

private theorem c_even_ge8_wheel_universal_fail (n : Nat) (hn : 8 ≤ n) :
    25 * (9 ^ n + 9 * 8 ^ (n - 1)) ^ 2
    < 17 * (1 + 8 ^ (n - 1)) * (17 ^ n + 17 * 8 ^ (n - 1)) := by
  have h1 : 9 * 8 ^ (n - 1) ≤ 9 ^ n := by
    have hle := nat_pow_le_pow_left (by decide : 8 ≤ 9) (n - 1)
    have hmul := Nat.mul_le_mul_left 9 hle
    rw [nat_mul_pow_pred 9 n (by omega)] at hmul
    exact hmul
  have hLHS : 8 * (25 * (9 ^ n + 9 * 8 ^ (n - 1)) ^ 2) ≤ 800 * 81 ^ n := by
    have hsum : 9 ^ n + 9 * 8 ^ (n - 1) ≤ 2 * 9 ^ n := by omega
    have hsq := nat_pow_le_pow_left hsum 2
    have h2sq : (2 * 9 ^ n) ^ 2 = 4 * 81 ^ n := by
      rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm n 2, Nat.pow_mul]
    rw [h2sq] at hsq
    omega
  have hRHS : 17 * 136 ^ n ≤ 8 * (17 * (1 + 8 ^ (n - 1)) * (17 ^ n + 17 * 8 ^ (n - 1))) := by
    have h136 : 8 * 8 ^ (n - 1) * 17 ^ n = 136 ^ n := by
      rw [nat_mul_pow_pred 8 n (by omega), ← Nat.mul_pow]
    have hmul := Nat.mul_le_mul (by omega : 8 ^ (n - 1) ≤ 1 + 8 ^ (n - 1))
                                (by omega : 17 ^ n ≤ 17 ^ n + 17 * 8 ^ (n - 1))
    have hmul2 := Nat.mul_le_mul_left (8 * 17) hmul
    have hL : 8 * 17 * (8 ^ (n - 1) * 17 ^ n) = 17 * 136 ^ n := by
      rw [← h136]
      calc 8 * 17 * (8 ^ (n - 1) * 17 ^ n)
          = 17 * (8 * (8 ^ (n - 1) * 17 ^ n)) := by rw [Nat.mul_comm 8 17, Nat.mul_assoc]
        _ = 17 * (8 * 8 ^ (n - 1) * 17 ^ n) := by rw [Nat.mul_assoc 8]
    have hR : 8 * 17 * ((1 + 8 ^ (n - 1)) * (17 ^ n + 17 * 8 ^ (n - 1)))
        = 8 * (17 * (1 + 8 ^ (n - 1)) * (17 ^ n + 17 * 8 ^ (n - 1))) := by
      rw [Nat.mul_assoc 8 17, Nat.mul_assoc 17]
    rw [hL, hR] at hmul2
    exact hmul2
  have hExp : ∀ k : Nat, 800 * 81 ^ (k + 8) < 17 * 136 ^ (k + 8) := by
    intro k
    induction k with
    | zero => decide
    | succ k ih =>
        have hstep : 800 * 81 ^ (k + 1 + 8) = (800 * 81 ^ (k + 8)) * 81 := by
          have : k + 1 + 8 = (k + 8) + 1 := by omega
          rw [this, Nat.pow_succ, Nat.mul_assoc]
        have hstepR : 17 * 136 ^ (k + 1 + 8) = (17 * 136 ^ (k + 8)) * 136 := by
          have : k + 1 + 8 = (k + 8) + 1 := by omega
          rw [this, Nat.pow_succ, Nat.mul_assoc]
        rw [hstep, hstepR]
        exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ih (by decide))
                                 (Nat.mul_le_mul_left _ (by decide))
  have hinst := hExp (n - 8)
  have hn8 : n - 8 + 8 = n := by omega
  rw [hn8] at hinst
  omega

/-- THEOREM 5: Complete Generalized-Wheel Phase Transition (C_6 + K_8 sharp cutoff & all n ≥ 8, m ≥ 0 fail). -/
theorem c6_km_phase_transition_and_wheels_all_n_m :
    (check_c6_km_fail 0 = true ∧ check_c6_km_fail 1 = true ∧ check_c6_km_fail 2 = true ∧
     check_c6_km_fail 3 = true ∧ check_c6_km_fail 4 = true ∧ check_c6_km_fail 5 = true ∧
     check_c6_km_fail 6 = true ∧ check_c6_km_fail 7 = true) ∧
    (∀ a b : Int, 0 ≤ a → 0 < b → 0 < evalHom H8_coeffs a b) ∧
    (∀ n m : Nat, 8 ≤ n →
      (8 * m + 17) * 25 * (9 ^ n + 9 * 8 ^ (n - 1)) ^ 2
      < (8 * m + 25) * 17 * (1 + 8 ^ (n - 1)) * (17 ^ n + 17 * 8 ^ (n - 1))) := by
  refine ⟨⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩, ?_, ?_⟩
  · intro a b ha hb
    cases Int.le_total (5 * a) b with
    | inl h1 =>
        exact evalHom_pos_on_interval H8_coeffs 0 1 1 5 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
    | inr h1 =>
        cases Int.le_total (4 * a) b with
        | inl h2 =>
            exact evalHom_pos_on_interval H8_coeffs 1 1 5 4 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
        | inr h2 =>
            cases Int.le_total (3 * a) b with
            | inl h3 =>
                exact evalHom_pos_on_interval H8_coeffs 1 1 4 3 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
            | inr h3 =>
                exact evalHom_pos_on_tail H8_coeffs 1 3 a b (by decide) rfl rfl (by decide) hb (by omega)
  · intro n m hn
    have hbase := c_even_ge8_wheel_universal_fail n hn
    have hfin := Nat.lt_of_lt_of_le
      (Nat.mul_lt_mul_of_pos_left hbase (by omega : 0 < 8 * m + 17))
      (Nat.mul_le_mul_right _ (by omega : 8 * m + 17 ≤ 8 * m + 25))
    simpa [Nat.mul_assoc] using hfin

-- ============================================================================
-- THEOREM 6: 1-Reduced C_4 Positivity & Exact C_4-Book B_m(4) Classification
-- ============================================================================

private def B24_coeffs : List Int :=
  [4, -26, 2, 152, 276, 354, 406, 340, 176, 50, 6]

theorem c4_books_exact_classification_all_m :
    (∀ a b : Int, 0 ≤ a → 0 < b →
      0 < b ^ 4 - 2 * a * b ^ 3 + 5 * a ^ 2 * b ^ 2 + 8 * a ^ 3 * b + 3 * a ^ 4) ∧
    (∀ a b : Int, 0 ≤ a → 0 < b → 0 < evalHom B24_coeffs a b) ∧
    (∀ m : Nat, 3 ≤ m → 45 * 441 ^ m < 13 * 793 ^ m) := by
  refine ⟨?_, ?_, ?_⟩
  · intro a b ha hb
    have h1 : 0 ≤ (b * b - a * b) * (b * b - a * b) := int_sq_nonneg _
    have h2 : 0 ≤ 4 * (a * a * (b * b)) := Int.mul_nonneg (by decide) (Int.mul_nonneg (int_sq_nonneg a) (int_sq_nonneg b))
    have h3 : 0 ≤ 8 * (a * a * a * b) := Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.mul_nonneg (int_sq_nonneg a) ha) (Int.le_of_lt hb))
    have h4 : 0 ≤ 3 * (a * a * a * a) := Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.mul_nonneg (int_sq_nonneg a) ha) ha)
    have hId : b ^ 4 - 2 * a * b ^ 3 + 5 * a ^ 2 * b ^ 2 + 8 * a ^ 3 * b + 3 * a ^ 4 =
        (b * b - a * b) * (b * b - a * b) + 4 * (a * a * (b * b)) + 8 * (a * a * a * b) + 3 * (a * a * a * a) := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have hsq : (b * b - a * b) * (b * b - a * b) =
          b * b * b * b - 2 * (a * (b * b * b)) + a * a * (b * b) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have e1 : b * b * (b * b) = b * b * b * b := (Int.mul_assoc _ _ _).symm
        have e2 : b * b * (a * b) = a * (b * b * b) := by
          calc b * b * (a * b) = (a * b) * (b * b) := Int.mul_comm _ _
            _ = a * (b * (b * b)) := Int.mul_assoc _ _ _
            _ = a * (b * b * b) := by rw [Int.mul_assoc]
        have e3 : a * b * (b * b) = a * (b * b * b) := by rw [Int.mul_assoc, Int.mul_assoc]
        have e4 : a * b * (a * b) = a * a * (b * b) := by
          calc a * b * (a * b) = a * (b * (a * b)) := Int.mul_assoc _ _ _
            _ = a * (a * (b * b)) := by rw [← Int.mul_assoc b a b, Int.mul_comm b a, Int.mul_assoc]
            _ = a * a * (b * b) := (Int.mul_assoc _ _ _).symm
        rw [e1, e2, e3, e4]; omega
      have f0 : 2 * a * (b * b * b) = 2 * (a * (b * b * b)) := Int.mul_assoc 2 a _
      have f1 : 5 * (a * a) * (b * b) = 5 * (a * a * (b * b)) := Int.mul_assoc 5 (a * a) (b * b)
      have f2 : 8 * (a * a * a) * b = 8 * (a * a * a * b) := Int.mul_assoc 8 (a * a * a) b
      rw [hsq, f0, f1, f2]; omega
    rw [hId]
    cases int_lt_or_ge 0 a with
    | inl haPos =>
        have h2pos : 0 < 4 * (a * a * (b * b)) :=
          Int.mul_pos (by decide) (Int.mul_pos (Int.mul_pos haPos haPos) (Int.mul_pos hb hb))
        omega
    | inr haLe =>
        have ha0 : a = 0 := by omega
        subst ha0
        have hb4 : 0 < (b * b) * (b * b) := Int.mul_pos (Int.mul_pos hb hb) (Int.mul_pos hb hb)
        simpa using hb4
  · intro a b ha hb
    cases Int.le_total (4 * a) b with
    | inl h1 =>
        exact evalHom_pos_on_interval B24_coeffs 0 1 1 4 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
    | inr h1 =>
        exact evalHom_pos_on_tail B24_coeffs 1 4 a b (by decide) rfl rfl (by decide) hb (by omega)
  · intro m hm
    have hInd : ∀ k : Nat, 45 * 441 ^ (k + 3) < 13 * 793 ^ (k + 3) := by
      intro k
      induction k with
      | zero => decide
      | succ k ih =>
          have hL : 45 * 441 ^ (k + 1 + 3) = (45 * 441 ^ (k + 3)) * 441 := by
            have : k + 1 + 3 = (k + 3) + 1 := by omega
            rw [this, Nat.pow_succ, Nat.mul_assoc]
          have hR : 13 * 793 ^ (k + 1 + 3) = (13 * 793 ^ (k + 3)) * 793 := by
            have : k + 1 + 3 = (k + 3) + 1 := by omega
            rw [this, Nat.pow_succ, Nat.mul_assoc]
          rw [hL, hR]
          exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ih (by decide))
                                   (Nat.mul_le_mul_left _ (by decide))
    have hinst := hInd (m - 3)
    have hm3 : m - 3 + 3 = m := by omega
    rw [hm3] at hinst
    exact hinst

-- ============================================================================
-- THEOREM 7: Complete Classification of Complete Bipartite Graphs K_{2,m}
-- ============================================================================

private theorem k2_odd_regime_unit (k a b : Nat) (hk : 1 ≤ k) (hb : 1 ≤ b) (hab : a ≤ b) :
    a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
    < ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2 := by
  have hbPos : 0 < b := by omega
  have habPos : 0 < a + b := by omega
  have hB1 : 16 * (a ^ (2 * k) * (a + 2 * b) ^ (2 * k)) ≤ 9 * (a + b) ^ (4 * k) := by
    have h4 : 4 * (a * (a + 2 * b)) ≤ 3 * (a + b) ^ 2 := by
      have hsq : (a + b) ^ 2 = a * a + 2 * (a * b) + b * b := by
        rw [nat_add_sq, nat_sq, nat_sq, Nat.mul_assoc 2 a b]
      have ha2 : a * a ≤ b * b := Nat.mul_le_mul hab hab
      have hab2 : a * b ≤ b * b := Nat.mul_le_mul_right b hab
      have h2b : a * (2 * b) = 2 * (a * b) := by rw [Nat.mul_comm a (2 * b), Nat.mul_assoc, Nat.mul_comm b a]
      rw [hsq, Nat.mul_add, h2b]
      omega
    have hpow := nat_pow_le_pow_left h4 (2 * k)
    rw [Nat.mul_pow, Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul] at hpow
    have h4k : 2 * (2 * k) = 4 * k := by omega
    rw [h4k] at hpow
    have h34 : 16 * 3 ^ (2 * k) ≤ 9 * 4 ^ (2 * k) := by
      have hsplit : 2 * k = 2 + 2 * (k - 1) := by omega
      rw [hsplit, Nat.pow_add, Nat.pow_add]
      have hle := nat_pow_le_pow_left (by decide : 3 ≤ 4) (2 * (k - 1))
      have hmul := Nat.mul_le_mul_left (16 * 9) hle
      have hL : 16 * (3 ^ 2 * 3 ^ (2 * (k - 1))) = 16 * 9 * 3 ^ (2 * (k - 1)) := by
        rw [← Nat.mul_assoc]
      have hR : 9 * (4 ^ 2 * 4 ^ (2 * (k - 1))) = 16 * 9 * 4 ^ (2 * (k - 1)) := by
        rw [← Nat.mul_assoc]
      rw [hL, hR]; exact hmul
    have h1 := Nat.mul_le_mul_left 16 hpow
    have h2 : 16 * (3 ^ (2 * k) * (a + b) ^ (4 * k)) ≤ 9 * 4 ^ (2 * k) * (a + b) ^ (4 * k) := by
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ h34
    have h3 := Nat.le_trans h1 h2
    have h4pos : 0 < 4 ^ (2 * k) := nat_pow_pos (by decide) (2 * k)
    have hL : 16 * (4 ^ (2 * k) * (a ^ (2 * k) * (a + 2 * b) ^ (2 * k)))
        = 4 ^ (2 * k) * (16 * (a ^ (2 * k) * (a + 2 * b) ^ (2 * k))) := by
      rw [← Nat.mul_assoc, Nat.mul_comm 16, Nat.mul_assoc]
    have hR : 9 * 4 ^ (2 * k) * (a + b) ^ (4 * k) = 4 ^ (2 * k) * (9 * (a + b) ^ (4 * k)) := by
      rw [Nat.mul_comm 9, Nat.mul_assoc]
    rw [hL, hR] at h3
    exact Nat.le_of_mul_le_mul_left h3 h4pos
  have hB2 : 4 * a ^ (2 * k) ≤ (a + b) ^ (2 * k) := by
    have h2a : 2 * a ≤ a + b := by omega
    have hpow := nat_pow_le_pow_left h2a (2 * k)
    rw [Nat.mul_pow] at hpow
    have h2k : 4 ≤ 2 ^ (2 * k) := by
      have hsplit : 2 * k = 2 + 2 * (k - 1) := by omega
      rw [hsplit, Nat.pow_add]
      have hpos := nat_pow_pos (by decide : 0 < 2) (2 * (k - 1))
      omega
    exact Nat.le_trans (Nat.mul_le_mul_right (a ^ (2 * k)) h2k) hpow
  have hB1b' : 16 * (a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2) ≤ 9 * ((a + b) ^ (4 * k) * b ^ 2) := by
    have h := Nat.mul_le_mul_right (b ^ 2) hB1
    simpa [Nat.mul_assoc] using h
  have hB2b : 16 * (a ^ (2 * k) * (a + b) ^ (2 * k) * b ^ 2) ≤ 4 * ((a + b) ^ (4 * k) * b ^ 2) := by
    have h1 := Nat.mul_le_mul_right ((a + b) ^ (2 * k) * b ^ 2) hB2
    have hmul4 := Nat.mul_le_mul_left 4 h1
    have hL : 4 * (4 * a ^ (2 * k) * ((a + b) ^ (2 * k) * b ^ 2))
        = 16 * (a ^ (2 * k) * (a + b) ^ (2 * k) * b ^ 2) := by
      calc 4 * (4 * a ^ (2 * k) * ((a + b) ^ (2 * k) * b ^ 2))
          = (4 * 4) * (a ^ (2 * k) * ((a + b) ^ (2 * k) * b ^ 2)) := by
              rw [Nat.mul_assoc 4 (a ^ (2 * k)), ← Nat.mul_assoc 4 4]
        _ = 16 * (a ^ (2 * k) * (a + b) ^ (2 * k) * b ^ 2) := by rw [← Nat.mul_assoc (a ^ (2 * k))]
    have hR : 4 * ((a + b) ^ (2 * k) * ((a + b) ^ (2 * k) * b ^ 2)) = 4 * ((a + b) ^ (4 * k) * b ^ 2) := by
      congr 1
      rw [← Nat.mul_assoc, ← Nat.pow_add]
      have : 2 * k + 2 * k = 4 * k := by omega
      rw [this]
    rw [hL, hR] at hmul4
    exact hmul4
  have hCross : a ^ (2 * k) * b * (a + b) ^ (2 * k + 1)
      = a ^ (2 * k) * (a + b) ^ (2 * k) * b ^ 2 + a ^ (2 * k + 1) * (a + b) ^ (2 * k) * b := by
    rw [Nat.pow_succ (a + b) (2 * k), Nat.mul_add, Nat.mul_add, Nat.pow_succ a (2 * k), nat_sq b]
    have e1 : a ^ (2 * k) * b * ((a + b) ^ (2 * k) * a) = a ^ (2 * k) * a * (a + b) ^ (2 * k) * b := by
      calc a ^ (2 * k) * b * ((a + b) ^ (2 * k) * a)
          = a ^ (2 * k) * (b * ((a + b) ^ (2 * k) * a)) := Nat.mul_assoc _ _ _
        _ = a ^ (2 * k) * ((a * (a + b) ^ (2 * k)) * b) := by
            rw [Nat.mul_comm ((a + b) ^ (2 * k)) a, Nat.mul_comm b]
        _ = a ^ (2 * k) * a * (a + b) ^ (2 * k) * b := by rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    have e2 : a ^ (2 * k) * b * ((a + b) ^ (2 * k) * b) = a ^ (2 * k) * (a + b) ^ (2 * k) * (b * b) := by
      calc a ^ (2 * k) * b * ((a + b) ^ (2 * k) * b)
          = a ^ (2 * k) * (b * ((a + b) ^ (2 * k) * b)) := Nat.mul_assoc _ _ _
        _ = a ^ (2 * k) * ((a + b) ^ (2 * k) * (b * b)) := by
            rw [← Nat.mul_assoc b, Nat.mul_comm b ((a + b) ^ (2 * k)), Nat.mul_assoc]
        _ = a ^ (2 * k) * (a + b) ^ (2 * k) * (b * b) := (Nat.mul_assoc _ _ _).symm
    omega
  have hRHS_ge : (a + b) ^ (4 * k) * b ^ 2 + 2 * (a ^ (2 * k + 1) * (a + b) ^ (2 * k) * b)
      ≤ ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2 := by
    rw [nat_add_sq ((a + b) ^ (2 * k) * b) (a ^ (2 * k + 1))]
    have e1 : ((a + b) ^ (2 * k) * b) ^ 2 = (a + b) ^ (4 * k) * b ^ 2 := by
      rw [Nat.mul_pow, ← Nat.pow_mul]; congr 1; congr 1; omega
    have e2 : 2 * ((a + b) ^ (2 * k) * b) * a ^ (2 * k + 1) = 2 * (a ^ (2 * k + 1) * (a + b) ^ (2 * k) * b) := by
      rw [Nat.mul_assoc 2, Nat.mul_comm ((a + b) ^ (2 * k) * b) (a ^ (2 * k + 1)), ← Nat.mul_assoc (a ^ (2 * k + 1))]
    rw [e1, e2]; omega
  have hStrict : 0 < (a + b) ^ (4 * k) * b ^ 2 :=
    Nat.mul_pos (nat_pow_pos habPos _) (nat_pow_pos hbPos 2)
  have hLHS_exp : a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
      = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2 + a ^ (2 * k) * (a + b) ^ (2 * k) * b ^ 2
        + a ^ (2 * k + 1) * (a + b) ^ (2 * k) * b := by
    rw [Nat.mul_add, hCross]
    have e0 : a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b) = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2 := by
      rw [nat_sq b]
      calc a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b)
          = a ^ (2 * k) * (b * ((a + 2 * b) ^ (2 * k) * b)) := Nat.mul_assoc _ _ _
        _ = a ^ (2 * k) * ((a + 2 * b) ^ (2 * k) * (b * b)) := by
            rw [← Nat.mul_assoc b, Nat.mul_comm b ((a + 2 * b) ^ (2 * k)), Nat.mul_assoc]
        _ = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * (b * b) := (Nat.mul_assoc _ _ _).symm
    omega
  omega

private theorem k2_odd_regime_tail (k a b : Nat) (hk : 1 ≤ k) (hb : 1 ≤ b) (hba : b ≤ a) :
    (a ^ (2 * k) * b + (a - b) ^ (2 * k + 1)) * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
    < ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2 := by
  have hbPos : 0 < b := by omega
  have hP1 : a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2 < (a + b) ^ (4 * k) * b ^ 2 := by
    have hlt : a * (a + 2 * b) < (a + b) ^ 2 := by
      have hsq : (a + b) ^ 2 = a * a + 2 * (a * b) + b * b := by
        rw [nat_add_sq, nat_sq, nat_sq, Nat.mul_assoc 2 a b]
      have hbb : 0 < b * b := Nat.mul_pos hbPos hbPos
      have h2b : a * (2 * b) = 2 * (a * b) := by rw [Nat.mul_comm a (2 * b), Nat.mul_assoc, Nat.mul_comm b a]
      rw [hsq, Nat.mul_add, h2b]
      omega
    have hpow := nat_pow_lt_pow_left hlt (2 * k) (by omega)
    rw [Nat.mul_pow, ← Nat.pow_mul] at hpow
    have h4k : 2 * (2 * k) = 4 * k := by omega
    rw [h4k] at hpow
    exact Nat.mul_lt_mul_of_pos_right hpow (nat_pow_pos hbPos 2)
  have hP2 : (a - b) ^ (2 * k + 1) * (a + b) ^ (2 * k + 1) ≤ a ^ (4 * k + 2) := by
    have hle : (a - b) * (a + b) ≤ a ^ 2 := by rw [nat_diff_sq hba]; exact Nat.sub_le _ _
    have hpow := nat_pow_le_pow_left hle (2 * k + 1)
    rw [Nat.mul_pow, ← Nat.pow_mul] at hpow
    have h4k2 : 2 * (2 * k + 1) = 4 * k + 2 := by omega
    rw [h4k2] at hpow
    exact hpow
  have hP3 : a ^ (2 * k) * b * (a + b) ^ (2 * k + 1) + (a - b) ^ (2 * k + 1) * ((a + 2 * b) ^ (2 * k) * b)
      ≤ 2 * ((a + b) ^ (2 * k) * b * a ^ (2 * k + 1)) := by
    have hBase : (a - b) * (a + 2 * b) ≤ a * (a + b) := by
      have hde : a = (a - b) + b := by omega
      have hId : (a - b) * (a + 2 * b) + 2 * (b * b) = a * (a + b) := by
        calc (a - b) * (a + 2 * b) + 2 * (b * b)
            = (a - b) * a + 2 * ((a - b) * b) + 2 * (b * b) := by
                rw [Nat.mul_add, Nat.mul_comm (a - b) (2 * b), Nat.mul_assoc 2 b (a - b), Nat.mul_comm b (a - b)]
          _ = (a - b) * a + 2 * (((a - b) + b) * b) := by rw [Nat.add_mul, Nat.mul_add]; omega
          _ = (a - b) * a + 2 * (a * b) := by rw [← hde]
          _ = (a - b) * a + b * a + a * b := by rw [Nat.two_mul, Nat.mul_comm a b]; omega
          _ = ((a - b) + b) * a + a * b := by rw [Nat.add_mul]
          _ = a * a + a * b := by rw [← hde]
          _ = a * (a + b) := (Nat.mul_add a a b).symm
      omega
    have hpow := nat_pow_le_pow_left hBase (2 * k)
    rw [Nat.mul_pow, Nat.mul_pow] at hpow
    have hmul := Nat.mul_le_mul_left ((a - b) * b) hpow
    have hSplit : a ^ (2 * k) * b * (a + b) ^ (2 * k + 1) + (a - b) * b * (a ^ (2 * k) * (a + b) ^ (2 * k))
        = 2 * ((a + b) ^ (2 * k) * b * a ^ (2 * k + 1)) := by
      have h2a : (a + b) + (a - b) = 2 * a := by omega
      have hL1 : a ^ (2 * k) * b * (a + b) ^ (2 * k + 1) = (a + b) * (a ^ (2 * k) * (a + b) ^ (2 * k) * b) := by
        rw [Nat.pow_succ (a + b) (2 * k)]
        calc a ^ (2 * k) * b * ((a + b) ^ (2 * k) * (a + b))
            = a ^ (2 * k) * (b * ((a + b) ^ (2 * k) * (a + b))) := Nat.mul_assoc _ _ _
          _ = a ^ (2 * k) * ((a + b) * ((a + b) ^ (2 * k) * b)) := by
              rw [Nat.mul_comm ((a + b) ^ (2 * k)) (a + b), ← Nat.mul_assoc b, Nat.mul_comm b (a + b),
                  Nat.mul_assoc (a + b), Nat.mul_comm b ((a + b) ^ (2 * k))]
          _ = (a + b) * (a ^ (2 * k) * (a + b) ^ (2 * k) * b) := by
              rw [← Nat.mul_assoc, Nat.mul_comm (a ^ (2 * k)) (a + b), Nat.mul_assoc, Nat.mul_assoc]
      have hL2 : (a - b) * b * (a ^ (2 * k) * (a + b) ^ (2 * k)) = (a - b) * (a ^ (2 * k) * (a + b) ^ (2 * k) * b) := by
        calc (a - b) * b * (a ^ (2 * k) * (a + b) ^ (2 * k))
            = (a - b) * (b * (a ^ (2 * k) * (a + b) ^ (2 * k))) := Nat.mul_assoc _ _ _
          _ = (a - b) * (a ^ (2 * k) * (a + b) ^ (2 * k) * b) := by rw [Nat.mul_comm b]
      rw [hL1, hL2, ← Nat.add_mul, h2a, Nat.pow_succ a (2 * k)]
      calc 2 * a * (a ^ (2 * k) * (a + b) ^ (2 * k) * b)
          = 2 * (a * (a ^ (2 * k) * (a + b) ^ (2 * k) * b)) := Nat.mul_assoc _ _ _
        _ = 2 * ((a + b) ^ (2 * k) * b * (a ^ (2 * k) * a)) := by
            congr 1
            calc a * (a ^ (2 * k) * (a + b) ^ (2 * k) * b)
                = a * (a ^ (2 * k) * ((a + b) ^ (2 * k) * b)) := by rw [Nat.mul_assoc (a ^ (2 * k))]
              _ = (a * a ^ (2 * k)) * ((a + b) ^ (2 * k) * b) := (Nat.mul_assoc _ _ _).symm
              _ = (a + b) ^ (2 * k) * b * (a ^ (2 * k) * a) := by rw [Nat.mul_comm, Nat.mul_comm a (a ^ (2 * k))]
    have hL3 : (a - b) ^ (2 * k + 1) * ((a + 2 * b) ^ (2 * k) * b)
        = (a - b) * b * ((a - b) ^ (2 * k) * (a + 2 * b) ^ (2 * k)) := by
      rw [Nat.pow_succ (a - b) (2 * k)]
      calc (a - b) ^ (2 * k) * (a - b) * ((a + 2 * b) ^ (2 * k) * b)
          = (a - b) * (a - b) ^ (2 * k) * ((a + 2 * b) ^ (2 * k) * b) := by rw [Nat.mul_comm ((a - b) ^ (2 * k))]
        _ = (a - b) * ((a - b) ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b) := by rw [Nat.mul_assoc, Nat.mul_assoc]
        _ = (a - b) * (b * ((a - b) ^ (2 * k) * (a + 2 * b) ^ (2 * k))) := by
            rw [Nat.mul_comm ((a - b) ^ (2 * k) * (a + 2 * b) ^ (2 * k)) b]
        _ = (a - b) * b * ((a - b) ^ (2 * k) * (a + 2 * b) ^ (2 * k)) := (Nat.mul_assoc _ _ _).symm
    omega
  have hL : (a ^ (2 * k) * b + (a - b) ^ (2 * k + 1)) * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
      = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2
        + (a - b) ^ (2 * k + 1) * (a + b) ^ (2 * k + 1)
        + (a ^ (2 * k) * b * (a + b) ^ (2 * k + 1) + (a - b) ^ (2 * k + 1) * ((a + 2 * b) ^ (2 * k) * b)) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have e0 : a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b) = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * b ^ 2 := by
      rw [nat_sq b]
      calc a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b)
          = a ^ (2 * k) * (b * ((a + 2 * b) ^ (2 * k) * b)) := Nat.mul_assoc _ _ _
        _ = a ^ (2 * k) * ((a + 2 * b) ^ (2 * k) * (b * b)) := by
            rw [← Nat.mul_assoc b, Nat.mul_comm b ((a + 2 * b) ^ (2 * k)), Nat.mul_assoc]
        _ = a ^ (2 * k) * (a + 2 * b) ^ (2 * k) * (b * b) := (Nat.mul_assoc _ _ _).symm
    omega
  have hR : ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2
      = (a + b) ^ (4 * k) * b ^ 2 + a ^ (4 * k + 2) + 2 * ((a + b) ^ (2 * k) * b * a ^ (2 * k + 1)) := by
    rw [nat_add_sq ((a + b) ^ (2 * k) * b) (a ^ (2 * k + 1))]
    have e1 : ((a + b) ^ (2 * k) * b) ^ 2 = (a + b) ^ (4 * k) * b ^ 2 := by
      rw [Nat.mul_pow, ← Nat.pow_mul]; congr 1; congr 1; omega
    have e2 : (a ^ (2 * k + 1)) ^ 2 = a ^ (4 * k + 2) := by rw [← Nat.pow_mul]; congr 1; omega
    have e3 : 2 * ((a + b) ^ (2 * k) * b) * a ^ (2 * k + 1) = 2 * ((a + b) ^ (2 * k) * b * a ^ (2 * k + 1)) :=
      Nat.mul_assoc 2 _ _
    rw [e1, e2, e3]; omega
  omega

private def K24_coeffs : List Int :=
  [4, -18, 166, 498, 473, 246, 180, 176, 113, 40, 6]

theorem k2m_exact_classification_all_m :
    ((∀ k a b : Nat, 1 ≤ k → 1 ≤ b → a ≤ b →
      a ^ (2 * k) * b * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
      < ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2) ∧
     (∀ k a b : Nat, 1 ≤ k → 1 ≤ b → b ≤ a →
      (a ^ (2 * k) * b + (a - b) ^ (2 * k + 1)) * ((a + 2 * b) ^ (2 * k) * b + (a + b) ^ (2 * k + 1))
      < ((a + b) ^ (2 * k) * b + a ^ (2 * k + 1)) ^ 2)) ∧
    (∀ a b : Int, 0 ≤ a → 0 < b → 0 < evalHom K24_coeffs a b) ∧
    (∀ k : Nat, 3 ≤ k →
      21 * 11 * (11 ^ (2 * k - 1) * 10 + 1) ^ 2
      < 31 * (10 + 9 ^ (2 * k)) * (21 ^ (2 * k - 1) * 10 + 11 ^ (2 * k))) := by
  refine ⟨⟨k2_odd_regime_unit, k2_odd_regime_tail⟩, ?_, ?_⟩
  · intro a b ha hb
    cases Int.le_total (4 * a) b with
    | inl h1 =>
        exact evalHom_pos_on_interval K24_coeffs 0 1 1 4 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
    | inr h1 =>
        exact evalHom_pos_on_tail K24_coeffs 1 4 a b (by decide) rfl rfl (by decide) hb (by omega)
  · intro k hk
    cases k with
    | zero => omega
    | succ k1 =>
      cases k1 with
      | zero => omega
      | succ k2 =>
        cases k2 with
        | zero => omega
        | succ k3 =>
          cases k3 with
          | zero => decide
          | succ r =>
              suffices ∀ m : Nat, 8 ≤ m →
                  21 * 11 * (11 ^ (m - 1) * 10 + 1) ^ 2
                  < 31 * (10 + 9 ^ m) * (21 ^ (m - 1) * 10 + 11 ^ m) from
                this (2 * (r + 4)) (by omega)
              intro m hm
              have h1 : 11 ^ (m - 1) * 10 + 1 ≤ 11 ^ m := by
                have h11 : 11 ^ (m - 1) * 11 = 11 ^ m := nat_pow_pred_mul 11 m (by omega)
                have hpos : 1 ≤ 11 ^ (m - 1) := nat_pow_pos (by decide) (m - 1)
                omega
              have hLHS : 21 * (21 * 11 * (11 ^ (m - 1) * 10 + 1) ^ 2) ≤ 4851 * 121 ^ m := by
                have hsq := nat_pow_le_pow_left h1 2
                have h121 : (11 ^ m) ^ 2 = 121 ^ m := by
                  rw [← Nat.pow_mul, Nat.mul_comm m 2, Nat.pow_mul]
                rw [h121] at hsq
                omega
              have hRHS : 310 * 189 ^ m ≤ 21 * (31 * (10 + 9 ^ m) * (21 ^ (m - 1) * 10 + 11 ^ m)) := by
                have h189 : 9 ^ m * (21 * 21 ^ (m - 1)) = 189 ^ m := by
                  rw [nat_mul_pow_pred 21 m (by omega), ← Nat.mul_pow]
                have hmul := Nat.mul_le_mul (by omega : 9 ^ m ≤ 10 + 9 ^ m)
                                            (by omega : 21 ^ (m - 1) * 10 ≤ 21 ^ (m - 1) * 10 + 11 ^ m)
                have hmul2 := Nat.mul_le_mul_left (21 * 31) hmul
                have hL : 21 * 31 * (9 ^ m * (21 ^ (m - 1) * 10)) = 310 * 189 ^ m := by
                  rw [← h189]
                  calc 21 * 31 * (9 ^ m * (21 ^ (m - 1) * 10))
                      = 31 * (21 * (9 ^ m * (10 * 21 ^ (m - 1)))) := by
                          rw [Nat.mul_comm 21 31, Nat.mul_assoc, Nat.mul_comm (21 ^ (m - 1)) 10]
                    _ = 31 * (10 * (9 ^ m * (21 * 21 ^ (m - 1)))) := by
                          congr 1
                          calc 21 * (9 ^ m * (10 * 21 ^ (m - 1)))
                              = 9 ^ m * (21 * (10 * 21 ^ (m - 1))) := by
                                  rw [← Nat.mul_assoc, Nat.mul_comm 21 (9 ^ m), Nat.mul_assoc]
                            _ = 9 ^ m * (10 * (21 * 21 ^ (m - 1))) := by
                                  rw [← Nat.mul_assoc 21 10, Nat.mul_comm 21 10, Nat.mul_assoc]
                            _ = 10 * (9 ^ m * (21 * 21 ^ (m - 1))) := by
                                  rw [← Nat.mul_assoc, Nat.mul_comm (9 ^ m) 10, Nat.mul_assoc]
                    _ = 310 * (9 ^ m * (21 * 21 ^ (m - 1))) := (Nat.mul_assoc 31 10 _).symm
                have hR : 21 * 31 * ((10 + 9 ^ m) * (21 ^ (m - 1) * 10 + 11 ^ m))
                    = 21 * (31 * (10 + 9 ^ m) * (21 ^ (m - 1) * 10 + 11 ^ m)) := by
                  rw [Nat.mul_assoc 21 31, Nat.mul_assoc 31]
                rw [hL, hR] at hmul2
                exact hmul2
              have hExp : ∀ j : Nat, 4851 * 121 ^ (j + 8) < 310 * 189 ^ (j + 8) := by
                intro j
                induction j with
                | zero => decide
                | succ j ih =>
                    have hL : 4851 * 121 ^ (j + 1 + 8) = (4851 * 121 ^ (j + 8)) * 121 := by
                      have : j + 1 + 8 = (j + 8) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    have hR : 310 * 189 ^ (j + 1 + 8) = (310 * 189 ^ (j + 8)) * 189 := by
                      have : j + 1 + 8 = (j + 8) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    rw [hL, hR]
                    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ih (by decide))
                                             (Nat.mul_le_mul_left _ (by decide))
              have hinst := hExp (m - 8)
              have hm8 : m - 8 + 8 = m := by omega
              rw [hm8] at hinst
              omega

-- ============================================================================
-- THEOREM 8: K_{3,m} Opposite-Parity Law & K_{4,m} Dual-Window Breakdown
-- ============================================================================

private def K34_poly : List Int :=
  [4, -8, 121, 560, 1296, 1876, 1793, 1264, 725, 324, 100, 16]

private def pKabInt (a b : Nat) (num den : Int) : Int :=
  let f1 := num
  let f2 := num * (num - den)
  let f3 := f2 * (num - 2 * den)
  let f4 := f3 * (num - 3 * den)
  if a == 3 then
    f1 * den ^ 2 * (num - den) ^ b
    + 3 * f2 * den * (num - 2 * den) ^ b
    + f3 * (num - 3 * den) ^ b
  else
    f1 * den ^ 3 * (num - den) ^ b
    + 7 * f2 * den ^ 2 * (num - 2 * den) ^ b
    + 6 * f3 * den * (num - 3 * den) ^ b
    + f4 * (num - 4 * den) ^ b

private def checkKabFail (a b : Nat) (num den : Int) : Bool :=
  let p0 := pKabInt a b num den
  let pm := pKabInt a b (num - den) den
  let pp := pKabInt a b (num + den) den
  decide (p0 * p0 < pm * pp)

private theorem int_neg_pow_odd (c : Int) (t : Nat) : (-c) ^ (2 * t + 1) = -(c ^ (2 * t + 1)) := by
  have h1 : -c = (-1) * c := by omega
  rw [h1, Int.mul_pow, Int.pow_succ (-1), Int.pow_mul]
  have hsq : (-1 : Int) ^ 2 = 1 := by decide
  rw [hsq, Int.one_pow]
  omega

theorem k3m_k4m_bipartite_failure_all_m :
    (∀ k : Nat, 1 ≤ k →
      let m := 2 * k + 1
      let P0 : Int := 12 * 25 * 7 ^ m + 3 * 12 * 7 * 5 * 2 ^ m + 12 * 7 * 2 * (-3) ^ m
      let Pm : Int := 7 * 25 * 2 ^ m + 3 * 7 * 2 * 5 * (-3) ^ m + 7 * 2 * (-3) * (-8) ^ m
      let Pp : Int := 17 * 25 * 12 ^ m + 3 * 17 * 12 * 5 * 7 ^ m + 17 * 12 * 7 * 2 ^ m
      P0 * P0 < Pm * Pp) ∧
    (∀ a b : Int, 0 ≤ a → 0 < b → 0 < evalHom K34_poly a b) ∧
    (checkKabFail 4 4 5 2 = true ∧ checkKabFail 4 6 5 2 = true ∧
     checkKabFail 4 8 5 2 = true ∧ checkKabFail 4 10 5 2 = true ∧
     checkKabFail 4 5 16 5 = true ∧ checkKabFail 4 7 16 5 = true ∧
     checkKabFail 4 9 16 5 = true ∧ checkKabFail 4 11 16 5 = true) := by
  refine ⟨?_, ?_, ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩⟩
  · intro k hk
    cases k with
    | zero => omega
    | succ k1 =>
      cases k1 with
      | zero => decide
      | succ r =>
          suffices ∀ t : Nat, 2 ≤ t →
              let m := 2 * t + 1
              (12 * 25 * (7 : Int) ^ m + 3 * 12 * 7 * 5 * 2 ^ m + 12 * 7 * 2 * (-3) ^ m) *
              (12 * 25 * 7 ^ m + 3 * 12 * 7 * 5 * 2 ^ m + 12 * 7 * 2 * (-3) ^ m)
              < (7 * 25 * 2 ^ m + 3 * 7 * 2 * 5 * (-3) ^ m + 7 * 2 * (-3) * (-8) ^ m) *
                (17 * 25 * 12 ^ m + 3 * 17 * 12 * 5 * 7 ^ m + 17 * 12 * 7 * 2 ^ m) from
            this (r + 2) (by omega)
          intro t ht
          have h3neg : (-3 : Int) ^ (2 * t + 1) = -((3 : Int) ^ (2 * t + 1)) := int_neg_pow_odd 3 t
          have h8neg : (-8 : Int) ^ (2 * t + 1) = -((8 : Int) ^ (2 * t + 1)) := int_neg_pow_odd 8 t
          have hm5 : 5 ≤ 2 * t + 1 := by omega
          have hP0_nonneg : 0 ≤ (12 * 25 * (7 : Int) ^ (2 * t + 1) + 3 * 12 * 7 * 5 * 2 ^ (2 * t + 1)
              + 12 * 7 * 2 * (-3) ^ (2 * t + 1)) := by
            rw [h3neg]
            have hInt : ((3 ^ (2 * t + 1) : Nat) : Int) ≤ ((7 ^ (2 * t + 1) : Nat) : Int) :=
              Int.ofNat_le.mpr (nat_pow_le_pow_left (by decide) (2 * t + 1))
            simp only [Int.natCast_pow] at hInt
            change (3 : Int) ^ (2 * t + 1) ≤ (7 : Int) ^ (2 * t + 1) at hInt
            have h2pos : (0 : Int) ≤ (2 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            have h3pos : (0 : Int) ≤ (3 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            omega
          have hP0_ub : (12 * 25 * (7 : Int) ^ (2 * t + 1) + 3 * 12 * 7 * 5 * 2 ^ (2 * t + 1)
              + 12 * 7 * 2 * (-3) ^ (2 * t + 1)) ≤ 400 * (7 : Int) ^ (2 * t + 1) := by
            rw [h3neg]
            have h27 : 1260 * 2 ^ (2 * t + 1) ≤ 100 * 7 ^ (2 * t + 1) := by
              have hInd : ∀ j : Nat, 1260 * 2 ^ (j + 5) ≤ 100 * 7 ^ (j + 5) := by
                intro j
                induction j with
                | zero => decide
                | succ j ih =>
                    have hL : 1260 * 2 ^ (j + 1 + 5) = (1260 * 2 ^ (j + 5)) * 2 := by
                      have : j + 1 + 5 = (j + 5) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    have hR : 100 * 7 ^ (j + 1 + 5) = (100 * 7 ^ (j + 5)) * 7 := by
                      have : j + 1 + 5 = (j + 5) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    rw [hL, hR]
                    exact Nat.le_trans (Nat.mul_le_mul_right 2 ih) (Nat.mul_le_mul_left _ (by decide))
              have hinst := hInd (2 * t + 1 - 5)
              have hm' : 2 * t + 1 - 5 + 5 = 2 * t + 1 := by omega
              rw [hm'] at hinst; exact hinst
            have hInt := Int.ofNat_le.mpr h27
            simp only [Int.natCast_mul, Int.natCast_pow] at hInt
            change 1260 * (2 : Int) ^ (2 * t + 1) ≤ 100 * (7 : Int) ^ (2 * t + 1) at hInt
            have h3pos : (0 : Int) ≤ (3 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            omega
          have hPm_lb : 35 * (8 : Int) ^ (2 * t + 1) ≤
              (7 * 25 * (2 : Int) ^ (2 * t + 1) + 3 * 7 * 2 * 5 * (-3) ^ (2 * t + 1)
                + 7 * 2 * (-3) * (-8) ^ (2 * t + 1)) := by
            rw [h3neg, h8neg]
            have h38 : 210 * 3 ^ (2 * t + 1) ≤ 7 * 8 ^ (2 * t + 1) := by
              have hInd : ∀ j : Nat, 210 * 3 ^ (j + 5) ≤ 7 * 8 ^ (j + 5) := by
                intro j
                induction j with
                | zero => decide
                | succ j ih =>
                    have hL : 210 * 3 ^ (j + 1 + 5) = (210 * 3 ^ (j + 5)) * 3 := by
                      have : j + 1 + 5 = (j + 5) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    have hR : 7 * 8 ^ (j + 1 + 5) = (7 * 8 ^ (j + 5)) * 8 := by
                      have : j + 1 + 5 = (j + 5) + 1 := by omega
                      rw [this, Nat.pow_succ, Nat.mul_assoc]
                    rw [hL, hR]
                    exact Nat.le_trans (Nat.mul_le_mul_right 3 ih) (Nat.mul_le_mul_left _ (by decide))
              have hinst := hInd (2 * t + 1 - 5)
              have hm' : 2 * t + 1 - 5 + 5 = 2 * t + 1 := by omega
              rw [hm'] at hinst; exact hinst
            have hInt := Int.ofNat_le.mpr h38
            simp only [Int.natCast_mul, Int.natCast_pow] at hInt
            change 210 * (3 : Int) ^ (2 * t + 1) ≤ 7 * (8 : Int) ^ (2 * t + 1) at hInt
            have h2pos : (0 : Int) ≤ (2 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            omega
          have hPp_lb : 425 * (12 : Int) ^ (2 * t + 1) ≤
              (17 * 25 * (12 : Int) ^ (2 * t + 1) + 3 * 17 * 12 * 5 * 7 ^ (2 * t + 1)
                + 17 * 12 * 7 * 2 ^ (2 * t + 1)) := by
            have h7p : (0 : Int) ≤ (7 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            have h2p : (0 : Int) ≤ (2 : Int) ^ (2 * t + 1) := Int.pow_nonneg (by decide)
            omega
          have hP0_sq : (12 * 25 * (7 : Int) ^ (2 * t + 1) + 3 * 12 * 7 * 5 * 2 ^ (2 * t + 1)
              + 12 * 7 * 2 * (-3) ^ (2 * t + 1)) *
              (12 * 25 * (7 : Int) ^ (2 * t + 1) + 3 * 12 * 7 * 5 * 2 ^ (2 * t + 1)
              + 12 * 7 * 2 * (-3) ^ (2 * t + 1)) ≤ 160000 * (49 : Int) ^ (2 * t + 1) := by
            have hmul := Int.mul_le_mul hP0_ub hP0_ub hP0_nonneg (Int.le_trans hP0_nonneg hP0_ub)
            have h49 : (400 * (7 : Int) ^ (2 * t + 1)) * (400 * (7 : Int) ^ (2 * t + 1))
                = 160000 * (49 : Int) ^ (2 * t + 1) := by
              calc (400 * (7 : Int) ^ (2 * t + 1)) * (400 * (7 : Int) ^ (2 * t + 1))
                  = 400 * ((7 : Int) ^ (2 * t + 1) * (400 * (7 : Int) ^ (2 * t + 1))) := Int.mul_assoc _ _ _
                _ = 400 * (400 * ((7 : Int) ^ (2 * t + 1) * (7 : Int) ^ (2 * t + 1))) := by
                    rw [← Int.mul_assoc ((7 : Int) ^ (2 * t + 1)) 400,
                        Int.mul_comm ((7 : Int) ^ (2 * t + 1)) 400, Int.mul_assoc]
                _ = (400 * 400) * ((7 : Int) * 7) ^ (2 * t + 1) := by rw [← Int.mul_assoc, ← Int.mul_pow]
                _ = 160000 * (49 : Int) ^ (2 * t + 1) := rfl
            rw [h49] at hmul; exact hmul
          have hPmPp_lb : 14875 * (96 : Int) ^ (2 * t + 1) ≤
              (7 * 25 * (2 : Int) ^ (2 * t + 1) + 3 * 7 * 2 * 5 * (-3) ^ (2 * t + 1)
                + 7 * 2 * (-3) * (-8) ^ (2 * t + 1)) *
              (17 * 25 * (12 : Int) ^ (2 * t + 1) + 3 * 17 * 12 * 5 * 7 ^ (2 * t + 1)
                + 17 * 12 * 7 * 2 ^ (2 * t + 1)) := by
            have h8p : (0 : Int) ≤ 35 * (8 : Int) ^ (2 * t + 1) := Int.mul_nonneg (by decide) (Int.pow_nonneg (by decide))
            have h12p : (0 : Int) ≤ 425 * (12 : Int) ^ (2 * t + 1) := Int.mul_nonneg (by decide) (Int.pow_nonneg (by decide))
            have hmul := Int.mul_le_mul hPm_lb hPp_lb h12p (Int.le_trans h8p hPm_lb)
            have h96 : (35 * (8 : Int) ^ (2 * t + 1)) * (425 * (12 : Int) ^ (2 * t + 1))
                = 14875 * (96 : Int) ^ (2 * t + 1) := by
              calc (35 * (8 : Int) ^ (2 * t + 1)) * (425 * (12 : Int) ^ (2 * t + 1))
                  = 35 * ((8 : Int) ^ (2 * t + 1) * (425 * (12 : Int) ^ (2 * t + 1))) := Int.mul_assoc _ _ _
                _ = 35 * (425 * ((8 : Int) ^ (2 * t + 1) * (12 : Int) ^ (2 * t + 1))) := by
                    rw [← Int.mul_assoc ((8 : Int) ^ (2 * t + 1)) 425,
                        Int.mul_comm ((8 : Int) ^ (2 * t + 1)) 425, Int.mul_assoc]
                _ = (35 * 425) * ((8 : Int) * 12) ^ (2 * t + 1) := by rw [← Int.mul_assoc, ← Int.mul_pow]
                _ = 14875 * (96 : Int) ^ (2 * t + 1) := rfl
            rw [h96] at hmul; exact hmul
          have hExp : ∀ j : Nat, 160000 * 49 ^ (j + 5) < 14875 * 96 ^ (j + 5) := by
            intro j
            induction j with
            | zero => decide
            | succ j ih =>
                have hL : 160000 * 49 ^ (j + 1 + 5) = (160000 * 49 ^ (j + 5)) * 49 := by
                  have : j + 1 + 5 = (j + 5) + 1 := by omega
                  rw [this, Nat.pow_succ, Nat.mul_assoc]
                have hR : 14875 * 96 ^ (j + 1 + 5) = (14875 * 96 ^ (j + 5)) * 96 := by
                  have : j + 1 + 5 = (j + 5) + 1 := by omega
                  rw [this, Nat.pow_succ, Nat.mul_assoc]
                rw [hL, hR]
                exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ih (by decide))
                                         (Nat.mul_le_mul_left _ (by decide))
          have hinst := Int.ofNat_lt.mpr (hExp (2 * t + 1 - 5))
          have hm' : 2 * t + 1 - 5 + 5 = 2 * t + 1 := by omega
          rw [hm'] at hinst
          simp only [Int.natCast_mul, Int.natCast_pow] at hinst
          exact Int.lt_of_le_of_lt hP0_sq (Int.lt_of_lt_of_le hinst hPmPp_lb)
  · intro a b ha hb
    cases Int.le_total (2 * a) b with
    | inl h1 =>
        exact evalHom_pos_on_interval K34_poly 0 1 1 2 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
    | inr h1 =>
        cases Int.le_total a b with
        | inl h2 =>
            exact evalHom_pos_on_interval K34_poly 1 1 2 1 a b (by decide) rfl rfl (by decide) hb (by omega) (by omega)
        | inr h2 =>
            exact evalHom_pos_on_tail K34_poly 1 1 a b (by decide) rfl rfl (by decide) hb (by omega)

end WelshChromaticExtensions

-- Mandatory #print axioms audit (must contain ZERO sorryAx and ZERO Classical.choice)
#print axioms WelshChromaticExtensions.apex_join_welsh_identity
#print axioms WelshChromaticExtensions.unit_disk_quadratic_welsh_bound
#print axioms WelshChromaticExtensions.odd_cycle_2sum_reduced_welsh_all_k
#print axioms WelshChromaticExtensions.golden_ratio_even_cycle_upper_bound_all_n
#print axioms WelshChromaticExtensions.c6_km_phase_transition_and_wheels_all_n_m
#print axioms WelshChromaticExtensions.c4_books_exact_classification_all_m
#print axioms WelshChromaticExtensions.k2m_exact_classification_all_m
#print axioms WelshChromaticExtensions.k3m_k4m_bipartite_failure_all_m
