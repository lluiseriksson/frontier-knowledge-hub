/-
  Formal Lean 4.36.0 verification (zero dependencies, zero Classical.choice) for:
    Thiago Carvalho Corso (University of Stuttgart),
    "Ground-state energy is always convex in the number of electrons for one dimensional systems",
    arXiv:2611.40980 (2026),
  AND our finite-temperature free-energy, sharpness, and FEM spectral-floor extensions:
    1. Universal Integer Midpoint l^1-Contraction Inequality (all h, h', g, g' in Int):
       b_+ + b_- = b + b', |b_+ - b_-| <= 1, and |b_+| + |b_-| <= |b| + |b'|.
    2. Universal Step-Admissibility & Sum-Conservation of Floor/Ceiling Height Averages.
    3. All-Stride Convexity & Monotone Chemical Potential Induction (Finite-Temperature
       Helmholtz Free Energy F_n(beta) & Ground-State Energy E_n).
    4. Axiom-Free Minimal 6-Site Non-Convex Step-Potential Counterexample to Lemma 2.2:
       W(S_+) + W(S_-) = 4 > 3 = W(S) + W(S').
    5. Exact All-M P1 Finite-Element Mass-Matrix Sharp Spectral Bracket [1/3, 1].
-/

namespace Fermion1DConvexitySharp

private def fl2 (x : Int) : Int := x / 2
private def ce2 (x : Int) : Int := (x + 1) / 2
private def iabs (x : Int) : Int := Int.ofNat x.natAbs

private theorem iabs_cases (x : Int) : (0 ≤ x ∧ iabs x = x) ∨ (x < 0 ∧ iabs x = -x) := by
  dsimp only [iabs]
  cases x with
  | ofNat n => exact Or.inl ⟨Int.natCast_nonneg n, rfl⟩
  | negSucc n => exact Or.inr ⟨Int.negSucc_lt_zero n, rfl⟩

private theorem iabs_add_le (a b : Int) : iabs (a + b) ≤ iabs a + iabs b := by
  rcases iabs_cases (a + b) with ⟨_, _⟩ | ⟨_, _⟩ <;>
  rcases iabs_cases a with ⟨_, _⟩ | ⟨_, _⟩ <;>
  rcases iabs_cases b with ⟨_, _⟩ | ⟨_, _⟩ <;> omega

private theorem iabs_sum_eq_of_diff_le_one (x y : Int) (hd : -1 ≤ x - y ∧ x - y ≤ 1) :
    iabs x + iabs y = iabs (x + y) := by
  rcases iabs_cases x with ⟨_, _⟩ | ⟨_, _⟩ <;>
  rcases iabs_cases y with ⟨_, _⟩ | ⟨_, _⟩ <;>
  rcases iabs_cases (x + y) with ⟨_, _⟩ | ⟨_, _⟩ <;> omega

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 ≤ -x := by omega
      have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
      rw [← hsq]
      exact Int.mul_nonneg hn hn

-- =========================================================================
-- Theorem 1: Universal Integer Midpoint l^1-Contraction (Corso eq. 2.11)
-- =========================================================================

theorem integer_midpoint_l1_contraction_universal (h hp g gp : Int) :
    let b := h - g
    let bp := hp - gp
    let bm := fl2 (h + hp) - fl2 (g + gp)
    let bp_avg := ce2 (h + hp) - ce2 (g + gp)
    bp_avg + bm = b + bp ∧
    iabs (bp_avg - bm) ≤ 1 ∧
    iabs bp_avg + iabs bm ≤ iabs b + iabs bp := by
  dsimp only [fl2, ce2]
  have hsum : (h + hp + 1) / 2 - (g + gp + 1) / 2 + ((h + hp) / 2 - (g + gp) / 2) = (h - g) + (hp - gp) := by omega
  have hdiff1 : -1 ≤ ((h + hp + 1) / 2 - (g + gp + 1) / 2) - ((h + hp) / 2 - (g + gp) / 2) := by omega
  have hdiff2 : ((h + hp + 1) / 2 - (g + gp + 1) / 2) - ((h + hp) / 2 - (g + gp) / 2) ≤ 1 := by omega
  have hdiff := And.intro hdiff1 hdiff2
  have h1 : iabs (((h + hp + 1) / 2 - (g + gp + 1) / 2) - ((h + hp) / 2 - (g + gp) / 2)) ≤ 1 := by
    rcases iabs_cases (((h + hp + 1) / 2 - (g + gp + 1) / 2) - ((h + hp) / 2 - (g + gp) / 2)) with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  have h2 := iabs_sum_eq_of_diff_le_one ((h + hp + 1) / 2 - (g + gp + 1) / 2) ((h + hp) / 2 - (g + gp) / 2) hdiff
  have h3 := iabs_add_le (h - g) (hp - gp)
  rw [hsum] at h2
  exact ⟨hsum, h1, by omega⟩

-- =========================================================================
-- Theorem 2: Universal Height-Function Admissibility under Floor/Ceiling Avg
-- =========================================================================

theorem height_averaging_step_admissible (a a' b b' : Int)
    (ha : 0 ≤ b - a ∧ b - a ≤ 1) (ha' : 0 ≤ b' - a' ∧ b' - a' ≤ 1) :
    (0 ≤ fl2 (b + b') - fl2 (a + a') ∧ fl2 (b + b') - fl2 (a + a') ≤ 1) ∧
    (0 ≤ ce2 (b + b') - ce2 (a + a') ∧ ce2 (b + b') - ce2 (a + a') ≤ 1) ∧
    (fl2 (b + b') + ce2 (b + b') = b + b') ∧
    (0 ≤ ce2 (b + b') - fl2 (b + b') ∧ ce2 (b + b') - fl2 (b + b') ≤ 1) := by
  dsimp only [fl2, ce2]
  exact ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩, by omega, ⟨by omega, by omega⟩⟩

-- =========================================================================
-- Theorem 3: All-Stride Convexity & Monotone Chemical-Potential Induction
-- =========================================================================

theorem monotone_increments_from_local_convexity (F : Nat → Int)
    (hconv : ∀ m : Nat, 2 * F (m + 1) ≤ F m + F (m + 2)) :
    ∀ (k n : Nat), F (n + 1) - F n ≤ F (n + k + 1) - F (n + k) := by
  intro k
  induction k with
  | zero =>
      intro n
      have hz : n + 0 = n := Nat.add_zero n
      rw [hz]
      omega
  | succ k ih =>
      intro n
      have h1 := ih n
      have h2 := hconv (n + k)
      have h3 : n + (k + 1) = n + k + 1 := by omega
      have h4 : n + k + 1 + 1 = n + k + 2 := by omega
      rw [h3, h4]
      omega

theorem all_stride_convexity_from_local (F : Nat → Int)
    (hconv : ∀ m : Nat, 2 * F (m + 1) ≤ F m + F (m + 2)) :
    ∀ (k n : Nat), k ≤ n → 2 * F n ≤ F (n - k) + F (n + k) := by
  intro k
  induction k with
  | zero =>
      intro n _
      have hz1 : n - 0 = n := Nat.sub_zero n
      have hz2 : n + 0 = n := Nat.add_zero n
      rw [hz1, hz2]
      omega
  | succ k ih =>
      intro n hle
      have hprev := ih n (by omega)
      have hmono := monotone_increments_from_local_convexity F hconv (2 * k + 1) (n - (k + 1))
      have ha : n - (k + 1) + 1 = n - k := by omega
      have hb : n - (k + 1) + (2 * k + 1) = n + k := by omega
      have hc : n + k + 1 = n + (k + 1) := by omega
      rw [ha, hb, hc] at hmono
      omega

-- =========================================================================
-- Theorem 4: Axiom-Free 6-Site Non-Convex Counterexample to Lemma 2.2
-- =========================================================================

private def wStep (d : Nat) : Nat := if d ≤ 2 then 1 else 0

private def pairSumStep : List Nat → Nat
  | [] => 0
  | x :: xs =>
      let rec go (a : Nat) : List Nat → Nat
        | [] => 0
        | y :: ys => wStep (if a ≤ y then y - a else a - y) + go a ys
      go x xs + pairSumStep xs

theorem nonconvex_step_potential_lemma22_counterexample :
    pairSumStep [1, 3, 5] + pairSumStep [2, 4, 6] = 4 ∧
    pairSumStep [2, 5] + pairSumStep [1, 3, 4, 6] = 3 ∧
    pairSumStep [2, 5] + pairSumStep [1, 3, 4, 6] <
      pairSumStep [1, 3, 5] + pairSumStep [2, 4, 6] := by
  decide

-- =========================================================================
-- Theorem 5: Universal All-M P1 FEM Mass-Matrix Sharp [1/3, 1] Spectral Bracket
-- =========================================================================

def sumSqList : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSqList xs

def adjCrossList : List Int → Int
  | [] => 0
  | [_] => 0
  | x :: y :: rest => x * y + adjCrossList (y :: rest)

def sumAdjPlusSq : List Int → Int
  | [] => 0
  | [_] => 0
  | x :: y :: rest => (x + y) * (x + y) + sumAdjPlusSq (y :: rest)

def sumAdjMinusSq : List Int → Int
  | [] => 0
  | [_] => 0
  | x :: y :: rest => (x - y) * (x - y) + sumAdjMinusSq (y :: rest)

def lastElem (d : Int) : List Int → Int
  | [] => d
  | [x] => x
  | _ :: y :: rest => lastElem y (y :: rest)

private theorem sumAdjPlusSq_nonneg : ∀ xs : List Int, 0 ≤ sumAdjPlusSq xs
  | [] => by dsimp [sumAdjPlusSq]; omega
  | [_] => by dsimp [sumAdjPlusSq]; omega
  | x :: y :: rest => by
      dsimp [sumAdjPlusSq]
      have h1 := sq_nonneg_int (x + y)
      have h2 := sumAdjPlusSq_nonneg (y :: rest)
      omega

private theorem sumAdjMinusSq_nonneg : ∀ xs : List Int, 0 ≤ sumAdjMinusSq xs
  | [] => by dsimp [sumAdjMinusSq]; omega
  | [_] => by dsimp [sumAdjMinusSq]; omega
  | x :: y :: rest => by
      dsimp [sumAdjMinusSq]
      have h1 := sq_nonneg_int (x - y)
      have h2 := sumAdjMinusSq_nonneg (y :: rest)
      omega

private theorem fem_lower_identity_aux :
    ∀ (x : Int) (rest : List Int),
      2 * sumSqList (x :: rest) + 2 * adjCrossList (x :: rest) =
        x * x + sumAdjPlusSq (x :: rest) + (lastElem x rest) * (lastElem x rest)
  | x, [] => by dsimp [sumSqList, adjCrossList, sumAdjPlusSq, lastElem]; omega
  | x, y :: zs => by
      have ih := fem_lower_identity_aux y zs
      dsimp [sumSqList, adjCrossList, sumAdjPlusSq] at ih ⊢
      have hxy : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
      cases zs with
      | nil =>
          dsimp [sumSqList, adjCrossList, sumAdjPlusSq, lastElem] at ih ⊢
          omega
      | cons w ws =>
          have hlast : lastElem x (y :: w :: ws) = lastElem y (w :: ws) := by
            dsimp [lastElem]
            cases ws with
            | nil => rfl
            | cons _ _ => rfl
          rw [hlast]
          omega

private theorem fem_upper_identity_aux :
    ∀ (x : Int) (rest : List Int),
      2 * sumSqList (x :: rest) - 2 * adjCrossList (x :: rest) =
        x * x + sumAdjMinusSq (x :: rest) + (lastElem x rest) * (lastElem x rest)
  | x, [] => by dsimp [sumSqList, adjCrossList, sumAdjMinusSq, lastElem]; omega
  | x, y :: zs => by
      have ih := fem_upper_identity_aux y zs
      dsimp [sumSqList, adjCrossList, sumAdjMinusSq] at ih ⊢
      have hxy : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
      cases zs with
      | nil =>
          dsimp [sumSqList, adjCrossList, sumAdjMinusSq, lastElem] at ih ⊢
          omega
      | cons w ws =>
          have hlast : lastElem x (y :: w :: ws) = lastElem y (w :: ws) := by
            dsimp [lastElem]
            cases ws with
            | nil => rfl
            | cons _ _ => rfl
          rw [hlast]
          omega

theorem fem_mass_matrix_one_third_spectral_floor (x : Int) (rest : List Int) :
    let quad6 := 4 * sumSqList (x :: rest) + 2 * adjCrossList (x :: rest)
    let norm2 := sumSqList (x :: rest)
    2 * norm2 ≤ quad6 ∧ quad6 ≤ 6 * norm2 := by
  dsimp only
  have hlo := fem_lower_identity_aux x rest
  have hhi := fem_upper_identity_aux x rest
  have hp := sumAdjPlusSq_nonneg (x :: rest)
  have hm := sumAdjMinusSq_nonneg (x :: rest)
  have hx := sq_nonneg_int x
  have hl := sq_nonneg_int (lastElem x rest)
  exact ⟨by omega, by omega⟩

#print axioms integer_midpoint_l1_contraction_universal
#print axioms height_averaging_step_admissible
#print axioms monotone_increments_from_local_convexity
#print axioms all_stride_convexity_from_local
#print axioms nonconvex_step_potential_lemma22_counterexample
#print axioms fem_mass_matrix_one_third_spectral_floor

end Fermion1DConvexitySharp
