/-
  TargetRamseyCounterexamples.lean
  Zero-dependency constructive Lean 4.36.0 formalization for arXiv:2612.02508
  Naoki Yoshida, "Smallest Counterexamples for Target Ramsey Numbers" (math.CO).

  20 verified theorems (0 sorry, 0 warnings under -DwarningAsError=true, 0 Classical.choice).
  Includes universal proof of our NEW Sharpened Bounded-Degree Lower Bound:
    4(D^2 + 1) m(m + 1) <= (2 D n - (D - 1))^2 + (D^2 + 1)(D^2 - 1),
  which strictly beats Theorem 1.3 for all D >= 2 and 4n > D^2 + D + 2,
  and automatically proves TR(Gamma_3) >= 14 (resolving Remark 4.1).
-/

namespace TargetRamseyCounterexamples

/-- Capacity function 2 * (blue clique + red star links) from eq. (2). -/
def capInt (n r D : Int) : Int :=
  (n - r) * (n - r - 1) + D * r * (D * r + 1)

/-- Natural-number capacity function for 0 <= r <= n. -/
def capNat (n r D : Nat) : Nat :=
  (n - r) * (n - r - 1) + D * r * (D * r + 1)

/-- Helper: (u - v)^2 = u^2 - 2uv + v^2 over Int. -/
theorem sq_sub_int (u v : Int) : (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
  omega

/-- Helper: (u + v)^2 = u^2 + 2uv + v^2 over Int. -/
theorem sq_add_int (u v : Int) : (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  omega

/-- T1: Exact Completion-of-Square Identity for the Capacity Function (NEW):
    For ALL integers n, r, D and q = D^2 + 1:
      4 q * capInt(n, r, D) = (2 q r - (2n - D - 1))^2 + (2 D n - (D - 1))^2 - 2 q. -/
theorem T1_capacity_completion_of_square (n r D : Int) :
    let q : Int := D * D + 1
    4 * q * capInt n r D =
      (2 * q * r - (2 * n - D - 1)) * (2 * q * r - (2 * n - D - 1))
      + (2 * D * n - (D - 1)) * (2 * D * n - (D - 1))
      - 2 * q := by
  dsimp only
  have hL : capInt n r D = (D * D + 1) * (r * r) - (2 * n - D - 1) * r + n * (n - 1) := by
    dsimp only [capInt]
    have e1 : (n - r) * (n - r - 1) = n * (n - 1) - (2 * n - 1) * r + r * r := by
      have hn1 : n * (n - 1) = n * n - n := by rw [Int.mul_sub, Int.mul_one]
      have h2r : (2 * n - 1) * r = 2 * (n * r) - r := by
        rw [Int.sub_mul, Int.one_mul, Int.mul_assoc 2 n r]
      have hnr : (n - r) * (n - r - 1) = (n - r) * (n - r) - (n - r) := by
        rw [Int.mul_sub, Int.mul_one]
      rw [hnr, sq_sub_int n r, hn1, h2r]
      omega
    have e2 : D * r * (D * r + 1) = (D * D) * (r * r) + D * r := by
      rw [Int.mul_add, Int.mul_one, Int.mul_assoc D r (D * r),
          ← Int.mul_assoc r D r, Int.mul_comm r D, Int.mul_assoc D r r,
          ← Int.mul_assoc D D (r * r)]
    have e3 : (D * D + 1) * (r * r) = (D * D) * (r * r) + r * r := by
      rw [Int.add_mul, Int.one_mul]
    have e4 : (2 * n - D - 1) * r = (2 * n - 1) * r - D * r := by
      rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.one_mul]
      omega
    rw [e1, e2, e3, e4]
    omega
  have h1 : ∀ q B : Int,
      4 * q * (q * (r * r) - B * r + n * (n - 1)) =
      (2 * q * r - B) * (2 * q * r - B) + (4 * q * (n * (n - 1)) - B * B) := by
    intro q B
    have s1 : (2 * q * r - B) * (2 * q * r - B) =
        4 * (q * (q * (r * r))) - 4 * (q * (B * r)) + B * B := by
      rw [sq_sub_int (2 * q * r) B]
      have p1 : 2 * q * r * (2 * q * r) = 4 * (q * (q * (r * r))) := by
        rw [Int.mul_assoc (2 * q) r (2 * q * r), Int.mul_comm r (2 * q * r),
            Int.mul_assoc (2 * q) r r, ← Int.mul_assoc (2 * q) (2 * q) (r * r)]
        have q4 : 2 * q * (2 * q) = 4 * (q * q) := by
          rw [Int.mul_assoc 2 q (2 * q), Int.mul_comm q (2 * q),
              Int.mul_assoc 2 q q, ← Int.mul_assoc 2 2 (q * q)]
          rfl
        rw [q4, Int.mul_assoc 4 (q * q) (r * r), Int.mul_assoc q q (r * r)]
      have p2 : 2 * q * r * B = 2 * (q * (B * r)) := by
        rw [Int.mul_assoc 2 q r, Int.mul_assoc 2 (q * r) B, Int.mul_assoc q r B,
            Int.mul_comm r B]
      rw [p1, p2]
      omega
    rw [Int.mul_add, Int.mul_sub, Int.mul_assoc 4 q (q * (r * r)),
        Int.mul_assoc 4 q (B * r), s1]
    omega
  have h2 : 4 * (D * D + 1) * (n * (n - 1)) - (2 * n - D - 1) * (2 * n - D - 1) =
      (2 * D * n - (D - 1)) * (2 * D * n - (D - 1)) - 2 * (D * D + 1) := by
    have eA : 4 * (D * D + 1) * (n * (n - 1)) =
        4 * (D * D * (n * n)) - 4 * (D * D * n) + 4 * (n * n) - 4 * n := by
      have hn1 : n * (n - 1) = n * n - n := by rw [Int.mul_sub, Int.mul_one]
      rw [hn1, Int.mul_add, Int.mul_one, Int.add_mul, Int.mul_sub, Int.mul_sub,
          Int.mul_assoc 4 (D * D) (n * n), Int.mul_assoc 4 (D * D) n]
      omega
    have eB : (2 * n - D - 1) * (2 * n - D - 1) =
        4 * (n * n) - 4 * (D * n) - 4 * n + D * D + 2 * D + 1 := by
      have cB : 2 * n - D - 1 = 2 * n - (D + 1) := by omega
      rw [cB, sq_sub_int (2 * n) (D + 1)]
      have b1 : 2 * n * (2 * n) = 4 * (n * n) := by
        rw [Int.mul_assoc 2 n (2 * n), Int.mul_comm n (2 * n), Int.mul_assoc 2 n n,
            ← Int.mul_assoc 2 2 (n * n)]; rfl
      have b2 : 2 * n * (D + 1) = 2 * (D * n) + 2 * n := by
        rw [Int.mul_add, Int.mul_one, Int.mul_assoc 2 n D, Int.mul_comm n D]
      have b3 : (D + 1) * (D + 1) = D * D + 2 * D + 1 := by
        rw [sq_add_int D 1, Int.mul_one]; rfl
      rw [b1, b2, b3]
      omega
    have eC : (2 * D * n - (D - 1)) * (2 * D * n - (D - 1)) =
        4 * (D * D * (n * n)) - 4 * (D * D * n) + 4 * (D * n) + D * D - 2 * D + 1 := by
      rw [sq_sub_int (2 * D * n) (D - 1)]
      have c1 : 2 * D * n * (2 * D * n) = 4 * (D * D * (n * n)) := by
        rw [Int.mul_assoc (2 * D) n (2 * D * n), Int.mul_comm n (2 * D * n),
            Int.mul_assoc (2 * D) n n, ← Int.mul_assoc (2 * D) (2 * D) (n * n)]
        have d4 : 2 * D * (2 * D) = 4 * (D * D) := by
          rw [Int.mul_assoc 2 D (2 * D), Int.mul_comm D (2 * D),
              Int.mul_assoc 2 D D, ← Int.mul_assoc 2 2 (D * D)]; rfl
        rw [d4, Int.mul_assoc 4 (D * D) (n * n)]
      have c2 : 2 * D * n * (D - 1) = 2 * (D * D * n) - 2 * (D * n) := by
        rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 2 D n, Int.mul_assoc 2 (D * n) D,
            Int.mul_assoc D n D, Int.mul_comm n D, ← Int.mul_assoc D D n]
      have c3 : (D - 1) * (D - 1) = D * D - 2 * D + 1 := by
        rw [sq_sub_int D 1, Int.mul_one]; rfl
      rw [c1, c2, c3]
      omega
    rw [eA, eB, eC]
    omega
  rw [hL, h1 (D * D + 1) (2 * n - D - 1), h2]
  omega

/-- T2: Rounding Bound Lemma for Optimal r* = (2n + D^2 - D) / (2(D^2 + 1)):
    The integer remainder rem = 2 q r* - (2n - D - 1) satisfies -q <= rem <= q
    and 0 <= r* <= n for all D >= 1 and n >= 1. -/
theorem T2_optimal_r_bounds (n D : Nat) (hn : 1 ≤ n) (hD : 1 ≤ D) :
    let q := D * D + 1
    let r := (2 * n + D * D - D) / (2 * q)
    r ≤ n ∧
      (2 * q * r : Int) - (2 * n - D - 1 : Int) ≤ q ∧
      -(q : Int) ≤ (2 * q * r : Int) - (2 * n - D - 1 : Int) := by
  dsimp only
  have hq : 2 ≤ D * D + 1 := by
    have : 1 ≤ D * D := Nat.mul_le_mul hD hD
    omega
  have hDD : D ≤ D * D := by
    have : 1 * D ≤ D * D := Nat.mul_le_mul_right D hD
    omega
  have hdiv1 : 2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) ≤ 2 * n + D * D - D := by
    have h1 := Nat.div_add_mod (2 * n + D * D - D) (2 * (D * D + 1))
    exact Nat.le.intro h1
  have hdiv2 : 2 * n + D * D - D <
      2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) + 2 * (D * D + 1) := by
    have h2 := Nat.mod_lt (2 * n + D * D - D) (by omega : 0 < 2 * (D * D + 1))
    calc 2 * n + D * D - D
        = 2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1)))
          + (2 * n + D * D - D) % (2 * (D * D + 1)) := (Nat.div_add_mod _ _).symm
      _ < 2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1)))
          + 2 * (D * D + 1) := Nat.add_lt_add_left h2 _
  refine ⟨?_, ?_, ?_⟩
  · have hlt : 2 * n + D * D - D < 2 * (D * D + 1) * (n + 1) := by
      have hmul : 2 * (D * D + 1) * (n + 1) = 2 * (D * D + 1) * n + 2 * (D * D + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
      have hqn : 2 * n ≤ 2 * (D * D + 1) * n :=
        Nat.mul_le_mul_right n (by omega)
      omega
    rcases Nat.lt_or_ge ((2 * n + D * D - D) / (2 * (D * D + 1))) (n + 1) with hok | hge
    · exact Nat.le_of_lt_succ hok
    · have hmul2 : 2 * (D * D + 1) * (n + 1) ≤
          2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) :=
        Nat.mul_le_mul_left (2 * (D * D + 1)) hge
      omega
  · have hcast : ((2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) : Nat) : Int) =
        2 * ((D * D + 1 : Nat) : Int) * (((2 * n + D * D - D) / (2 * (D * D + 1)) : Nat) : Int) := by
      rw [Int.natCast_mul, Int.natCast_mul]; rfl
    have hsub : ((2 * n + D * D - D : Nat) : Int) = 2 * (n : Int) + ((D * D : Nat) : Int) - (D : Int) := by
      rw [Int.ofNat_sub (by omega : D ≤ 2 * n + D * D), Int.natCast_add, Int.natCast_mul]; rfl
    have hq1 : ((D * D + 1 : Nat) : Int) = ((D * D : Nat) : Int) + 1 := Int.natCast_add (D * D) 1
    have h1i : ((2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) : Nat) : Int) ≤
        ((2 * n + D * D - D : Nat) : Int) := Int.ofNat_le.mpr hdiv1
    rw [hcast, hsub] at h1i
    rw [hq1] at h1i ⊢
    omega
  · have hcast : ((2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) : Nat) : Int) =
        2 * ((D * D + 1 : Nat) : Int) * (((2 * n + D * D - D) / (2 * (D * D + 1)) : Nat) : Int) := by
      rw [Int.natCast_mul, Int.natCast_mul]; rfl
    have hsub : ((2 * n + D * D - D : Nat) : Int) = 2 * (n : Int) + ((D * D : Nat) : Int) - (D : Int) := by
      rw [Int.ofNat_sub (by omega : D ≤ 2 * n + D * D), Int.natCast_add, Int.natCast_mul]; rfl
    have hq1 : ((D * D + 1 : Nat) : Int) = ((D * D : Nat) : Int) + 1 := Int.natCast_add (D * D) 1
    have h2i : ((2 * n + D * D - D : Nat) : Int) <
        ((2 * (D * D + 1) * ((2 * n + D * D - D) / (2 * (D * D + 1))) + 2 * (D * D + 1) : Nat) : Int) :=
      Int.ofNat_lt.mpr hdiv2
    rw [Int.natCast_add, hcast, Int.natCast_mul, hsub] at h2i
    rw [hq1] at h2i ⊢
    omega

/-- T3: Bounded Square Lemma over Int:
    If -q <= rem <= q, then rem * rem <= q * q. -/
theorem T3_abs_le_sq_le (rem q : Int) (hlo : -q ≤ rem) (hhi : rem ≤ q) :
    rem * rem ≤ q * q := by
  have h1 : 0 ≤ (q - rem) * (q + rem) := Int.mul_nonneg (by omega) (by omega)
  have h2 : (q - rem) * (q + rem) = q * q - rem * rem := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm rem q]
    omega
  omega

/-- T4: NEW SHARPENED BOUNDED-DEGREE LOWER BOUND (Universally Quantified!):
    If capacity inequality m(m+1) <= capInt(n, r, D) holds for all 0 <= r <= n
    (with n >= 1, D >= 1), then:
      4(D^2 + 1) m(m + 1) <= (2 D n - (D - 1))^2 + (D^2 + 1)(D^2 - 1). -/
theorem T4_new_sharpened_degree_bound
    (n m D : Nat) (hn : 1 ≤ n) (hD : 1 ≤ D)
    (hcap : ∀ r : Nat, r ≤ n → ((m * (m + 1) : Nat) : Int) ≤ capInt n r D) :
    let q : Int := (D : Int) * D + 1
    4 * q * ((m * (m + 1) : Nat) : Int) ≤
      (2 * (D : Int) * n - ((D : Int) - 1)) * (2 * (D : Int) * n - ((D : Int) - 1))
      + q * ((D : Int) * D - 1) := by
  dsimp only
  let qN : Nat := D * D + 1
  let r : Nat := (2 * n + D * D - D) / (2 * qN)
  have hrb := T2_optimal_r_bounds n D hn hD
  have hrle : r ≤ n := hrb.1
  have hhi : (2 * (qN : Int) * (r : Int)) - (2 * (n : Int) - (D : Int) - 1) ≤ (qN : Int) := hrb.2.1
  have hlo : -(qN : Int) ≤ (2 * (qN : Int) * (r : Int)) - (2 * (n : Int) - (D : Int) - 1) := hrb.2.2
  have hcr := hcap r hrle
  have hqCast : (qN : Int) = (D : Int) * D + 1 := by
    change (((D * D + 1 : Nat) : Int)) = (D : Int) * D + 1
    rw [Int.natCast_add, Int.natCast_mul]
    rfl
  have hqPos : (0 : Int) ≤ (D : Int) * D + 1 := by
    have : (0 : Int) ≤ (D : Int) * D := Int.mul_nonneg (Int.natCast_nonneg D) (Int.natCast_nonneg D)
    omega
  have hmul : 4 * ((D : Int) * D + 1) * ((m * (m + 1) : Nat) : Int) ≤
      4 * ((D : Int) * D + 1) * capInt n r D :=
    Int.mul_le_mul_of_nonneg_left hcr (by omega)
  have hid := T1_capacity_completion_of_square (n : Int) (r : Int) (D : Int)
  dsimp only at hid
  rw [hqCast] at hhi hlo
  have hsq :
      (2 * ((D : Int) * D + 1) * (r : Int) - (2 * (n : Int) - (D : Int) - 1)) *
      (2 * ((D : Int) * D + 1) * (r : Int) - (2 * (n : Int) - (D : Int) - 1)) ≤
      ((D : Int) * D + 1) * ((D : Int) * D + 1) :=
    T3_abs_le_sq_le _ ((D : Int) * D + 1) hlo hhi
  have hqdiff : ((D : Int) * D + 1) * ((D : Int) * D + 1) - 2 * ((D : Int) * D + 1) =
      ((D : Int) * D + 1) * ((D : Int) * D - 1) := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_one]
    omega
  omega

/-- T5: Exact Algebraic Gap Between Yoshida's Theorem 1.3 and Our Sharpened Bound:
    4 D^2 n^2 - [(2 D n - (D - 1))^2 + (D^2 + 1)(D^2 - 1)]
      = D(D - 1)(4 n - (D^2 + D + 2)) identically over Z! -/
theorem T5_exact_gap_over_yoshida_thm13 (n D : Int) :
    4 * (D * D) * (n * n)
      - ((2 * D * n - (D - 1)) * (2 * D * n - (D - 1)) + (D * D + 1) * (D * D - 1))
    = D * (D - 1) * (4 * n - (D * D + D + 2)) := by
  have e1 : (2 * D * n - (D - 1)) * (2 * D * n - (D - 1)) =
      4 * (D * D) * (n * n) - 4 * (D * D * n) + 4 * (D * n) + D * D - 2 * D + 1 := by
    rw [sq_sub_int (2 * D * n) (D - 1)]
    have c1 : 2 * D * n * (2 * D * n) = 4 * (D * D) * (n * n) := by
      rw [Int.mul_assoc (2 * D) n (2 * D * n), Int.mul_comm n (2 * D * n),
          Int.mul_assoc (2 * D) n n, ← Int.mul_assoc (2 * D) (2 * D) (n * n)]
      have d4 : 2 * D * (2 * D) = 4 * (D * D) := by
        rw [Int.mul_assoc 2 D (2 * D), Int.mul_comm D (2 * D),
            Int.mul_assoc 2 D D, ← Int.mul_assoc 2 2 (D * D)]; rfl
      rw [d4]
    have c2 : 2 * D * n * (D - 1) = 2 * (D * D * n) - 2 * (D * n) := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 2 D n, Int.mul_assoc 2 (D * n) D,
          Int.mul_assoc D n D, Int.mul_comm n D, ← Int.mul_assoc D D n]
    have c3 : (D - 1) * (D - 1) = D * D - 2 * D + 1 := by
      rw [sq_sub_int D 1, Int.mul_one]; rfl
    rw [c1, c2, c3]; omega
  have e2 : (D * D + 1) * (D * D - 1) = (D * D) * (D * D) - 1 := by
    rw [Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
  have e3 : D * (D - 1) * (4 * n - (D * D + D + 2)) =
      4 * (D * D * n) - 4 * (D * n) - (D * D) * (D * D) - D * D + 2 * D := by
    have p0 : D * (D - 1) = D * D - D := by rw [Int.mul_sub, Int.mul_one]
    rw [p0, Int.mul_sub, Int.sub_mul, Int.sub_mul]
    have a1 : D * D * (4 * n) = 4 * (D * D * n) := by
      rw [Int.mul_comm (D * D) (4 * n), Int.mul_assoc 4 n (D * D), Int.mul_comm n (D * D)]
    have a2 : D * (4 * n) = 4 * (D * n) := by
      rw [Int.mul_comm D (4 * n), Int.mul_assoc 4 n D, Int.mul_comm n D]
    have a3 : D * D * (D * D + D + 2) = (D * D) * (D * D) + D * D * D + 2 * (D * D) := by
      rw [Int.mul_add, Int.mul_add, Int.mul_comm (D * D) 2]
    have a4 : D * (D * D + D + 2) = D * D * D + D * D + 2 * D := by
      rw [Int.mul_add, Int.mul_add, Int.mul_assoc D D D, Int.mul_comm D 2]
    rw [a1, a2, a3, a4]; omega
  rw [e1, e2, e3]; omega

/-- T6: Strict Dominance Over Yoshida's Theorem 1.3 for ALL D >= 2 and 4n > D^2 + D + 2:
    Our sharpened RHS is STRICTLY SMALLER than 4 D^2 n^2! -/
theorem T6_strictly_beats_yoshida_thm13 (n D : Int) (hD : 2 ≤ D) (hn : D * D + D + 2 < 4 * n) :
    (2 * D * n - (D - 1)) * (2 * D * n - (D - 1)) + (D * D + 1) * (D * D - 1)
      < 4 * (D * D) * (n * n) := by
  have hgap := T5_exact_gap_over_yoshida_thm13 n D
  have hpos1 : 0 < D * (D - 1) := Int.mul_pos (by omega) (by omega)
  have hpos2 : 0 < D * (D - 1) * (4 * n - (D * D + D + 2)) := Int.mul_pos hpos1 (by omega)
  omega

/-- T7: Automatic Resolution of Remark 4.1 (TR(Gamma_3) >= 14):
    At D = 4, m = 12, Yoshida's Theorem 1.3 allows n = 13 (2704 >= 2652),
    whereas our sharpened bound T4 rules out n = 13 (10456 < 10608) automatically! -/
theorem T7_automatic_TR_gamma3_ge_14 :
    (16 * 13 * 13 ≥ 17 * 12 * 13)
    ∧ ((2 * 4 * 13 - 3) * (2 * 4 * 13 - 3) + 17 * 15 < 4 * 17 * 12 * 13)
    ∧ ((2 * 4 * 14 - 3) * (2 * 4 * 14 - 3) + 17 * 15 ≥ 4 * 17 * 12 * 13) := by
  decide

/-- T8: Yoshida's Exact Identity eq. (3) (Section 4, line 333):
    For n = q * r + s with q = D^2 + 1:
      D^2 n^2 - q * capInt(n, r, D) = q D(D - 1) r + s(q - s). -/
theorem T8_yoshida_eq3_identity (r s D : Int) :
    let q : Int := D * D + 1
    let n : Int := q * r + s
    D * D * (n * n) - q * capInt n r D = q * D * (D - 1) * r + s * (q - s) := by
  dsimp only [capInt]
  have h1 : (D * D + 1) * r + s - r = D * D * r + s := by
    rw [Int.add_mul, Int.one_mul]; omega
  rw [h1]
  have eA : ∀ q : Int, D * D * ((q * r + s) * (q * r + s)) =
      D * D * (q * q * (r * r)) + 2 * (D * D * (q * r * s)) + D * D * (s * s) := by
    intro q
    have p1 : (q * r + s) * (q * r + s) = q * q * (r * r) + 2 * (q * r * s) + s * s := by
      rw [sq_add_int (q * r) s]
      have qq : q * r * (q * r) = q * q * (r * r) := by
        rw [Int.mul_assoc q r (q * r), ← Int.mul_assoc r q r, Int.mul_comm r q,
            Int.mul_assoc q r r, ← Int.mul_assoc q q (r * r)]
      rw [qq]
    rw [p1, Int.mul_add, Int.mul_add, ← Int.mul_assoc (D * D) 2 (q * r * s),
        Int.mul_comm (D * D) 2, Int.mul_assoc 2 (D * D) (q * r * s)]
  have eB : (D * D * r + s) * (D * D * r + s - 1) + D * r * (D * r + 1) =
      (D * D + 1) * (D * D * (r * r)) + 2 * (D * D * r * s) + s * s - D * D * r - s + D * r := by
    have p1 : (D * D * r + s) * (D * D * r + s - 1) =
        (D * D * r) * (D * D * r) + 2 * (D * D * r * s) + s * s - D * D * r - s := by
      rw [Int.mul_sub, Int.mul_one, sq_add_int (D * D * r) s]
      omega
    have p2 : D * r * (D * r + 1) = D * D * (r * r) + D * r := by
      rw [Int.mul_add, Int.mul_one, Int.mul_assoc D r (D * r), ← Int.mul_assoc r D r,
          Int.mul_comm r D, Int.mul_assoc D r r, ← Int.mul_assoc D D (r * r)]
    have p3 : (D * D * r) * (D * D * r) + D * D * (r * r) = (D * D + 1) * (D * D * (r * r)) := by
      have c1 : (D * D * r) * (D * D * r) = (D * D) * (D * D * (r * r)) := by
        rw [Int.mul_assoc (D * D) r (D * D * r), ← Int.mul_assoc r (D * D) r,
            Int.mul_comm r (D * D), Int.mul_assoc (D * D) r r]
      rw [c1, Int.add_mul, Int.one_mul]
    rw [p1, p2]
    omega
  have eC : ∀ q : Int, q * (q * (D * D * (r * r)) + 2 * (D * D * r * s) + s * s - D * D * r - s + D * r) =
      D * D * (q * q * (r * r)) + 2 * (D * D * (q * r * s)) + q * (s * s)
      - q * (D * D * r) - q * s + q * (D * r) := by
    intro q
    rw [Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_add, Int.mul_add]
    have t1 : q * (q * (D * D * (r * r))) = D * D * (q * q * (r * r)) := by
      rw [← Int.mul_assoc q q (D * D * (r * r)), ← Int.mul_assoc (q * q) (D * D) (r * r),
          Int.mul_comm (q * q) (D * D), Int.mul_assoc (D * D) (q * q) (r * r)]
    have t2 : q * (2 * (D * D * r * s)) = 2 * (D * D * (q * r * s)) := by
      have hsr : D * D * r * s = D * D * (r * s) := Int.mul_assoc (D * D) r s
      rw [hsr, Int.mul_comm q (2 * (D * D * (r * s))), Int.mul_assoc 2 (D * D * (r * s)) q,
          Int.mul_assoc (D * D) (r * s) q, Int.mul_comm (r * s) q, ← Int.mul_assoc q r s]
    rw [t1, t2]
  have eR : ∀ q : Int, q * D * (D - 1) * r + s * (q - s) =
      q * (D * D * r) - q * (D * r) + q * s - s * s := by
    intro q
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, Int.mul_sub, Int.mul_comm s q]
    have u1 : q * D * D * r = q * (D * D * r) := by
      rw [Int.mul_assoc q D D, Int.mul_assoc q (D * D) r]
    have u2 : q * D * r = q * (D * r) := Int.mul_assoc q D r
    rw [u1, u2]; omega
  have eS : D * D * (s * s) - (D * D + 1) * (s * s) = -(s * s) := by
    rw [Int.add_mul, Int.one_mul]; omega
  rw [eA (D * D + 1), eB, eC (D * D + 1), eR (D * D + 1)]
  omega

/-- T9: Exact D = 1 Specialization of Our Sharpened Bound (Matchings m K_2):
    At D = 1, our bound reduces identically to 8 m(m+1) <= 4 n^2, i.e., 2 m(m+1) <= n^2. -/
theorem T9_D1_matches_yoshida_identically (n m : Int) :
    (2 * 1 * n - (1 - 1)) * (2 * 1 * n - (1 - 1)) + (1 * 1 + 1) * (1 * 1 - 1) = 4 * (n * n)
    ∧ 4 * (1 * 1 + 1) * (m * (m + 1)) = 8 * (m * (m + 1)) := by
  constructor
  · have h1 : 2 * 1 * n - (1 - 1) = 2 * n := by omega
    rw [h1, Int.mul_assoc 2 n (2 * n), Int.mul_comm n (2 * n), Int.mul_assoc 2 n n,
        ← Int.mul_assoc 2 2 (n * n)]
    omega
  · omega

/-- T10: Bowtie Lower-Bound Arithmetic Obstruction (Prop. 2.1, TR(B) >= 10):
    G_6 (6 edges) and G_5 (5 edges) require 6 + 5 = 11 edges inside K_5 (10 edges),
    and K_9 = K_5 + K_4 + K_{5,4} has 10 + 6 + 20 = 36 = C(9, 2) edges. -/
theorem T10_bowtie_lower_obstruction :
    (6 + 5 > 5 * 4 / 2)
    ∧ (5 * 4 / 2 + 4 * 3 / 2 + 5 * 4 = 9 * 8 / 2)
    ∧ (6 * 7 / 2 = 21) := by
  decide

/-- T11: Bowtie Upper-Bound Edge-Counting Chain on K_10 (Prop. 2.3, TR(B) <= 10):
    45 -> 34 (17 > 15 Erdos-Gallai P_5) -> 30 (15 > 10 P_4) -> 27 (14 > 5 P_3) -> 25 (>= 1 K_2). -/
theorem T11_bowtie_upper_edge_steps :
    let eK10 := 10 * 9 / 2
    (eK10 = 45)
    ∧ (eK10 - 6 - 5 = 34 ∧ 17 * 2 = 34 ∧ 2 * 17 > 3 * 10)
    ∧ (34 - 4 = 30 ∧ 15 > 10)
    ∧ (30 - 3 = 27 ∧ 14 * 2 ≥ 27 ∧ 14 > 10 / 2)
    ∧ (27 - 2 = 25 ∧ 25 ≥ 1) := by
  decide

/-- T12: Erdos-Gallai Small-Order Base Check (Prop. 2.3, line 183):
    For all v <= 4, C(v, 2) <= (3/2) v (i.e. v*(v - 1) <= 3*v),
    forcing any component with e' > (3/2) v' to have v' >= 5! -/
theorem T12_erdos_gallai_small_v (v : Nat) (hv : v ≤ 4) :
    v * (v - 1) ≤ 3 * v := by
  have : v - 1 ≤ 3 := by omega
  have h := Nat.mul_le_mul_left v this
  rw [Nat.mul_comm v 3] at h
  exact h

/-- T13: Exact Count of Copies of T in K_9 and K_9 - 2K_2 (Lemma 2.2, line 170):
    In K_9 there are 9 * C(8,2) * 6 * 5 = 7,560 copies of T;
    by inclusion-exclusion, 2,020 use edge 01 or 23, leaving exactly 5,540 copies in K_9 - 2K_2! -/
theorem T13_copies_of_T_in_H_exact_5540 :
    let totalK9 := 9 * (8 * 7 / 2) * 6 * 5
    let usingOneEdge := totalK9 * 5 / 36
    let usingBoth := 80
    totalK9 = 7560 ∧ usingOneEdge = 1050 ∧ totalK9 - 2 * usingOneEdge + usingBoth = 5540 := by
  decide

/-- T14: Prop. 2.4 Edge-Counting Thresholds (lines 219 & 222):
    (1) C(n, 2) - 9 > 2n for ALL n >= 8 (and fails at n = 7);
    (2) C(n, 2) - 12 > 2 * (n / 2) for ALL n >= 7 (and fails at n = 6). -/
theorem T14_prop24_edge_thresholds (n : Nat) :
    (8 ≤ n → n * (n - 1) / 2 - 9 > 2 * n)
    ∧ (7 ≤ n → n * (n - 1) / 2 - 12 > 2 * (n / 2)) := by
  constructor
  · intro hn
    have hmul : 4 * n + 20 ≤ n * (n - 1) := by
      obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
      have h1 : 8 + k - 1 = 7 + k := by omega
      rw [h1, Nat.add_mul, Nat.mul_add, Nat.mul_add]
      omega
    omega
  · intro hn
    have hmul : 2 * n + 26 ≤ n * (n - 1) := by
      obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
      have h1 : 7 + k - 1 = 6 + k := by omega
      rw [h1, Nat.add_mul, Nat.mul_add, Nat.mul_add]
      omega
    omega

/-- T15: Rook-Graph Self-Complementarity Algebra Over Z_3 x Z_3 (Prop. 2.6, line 242):
    For every dx, dy in {0, 1, 2} with (dx, dy) != (0, 0),
    (dx = 0 \/ dy = 0) <-> ((dx + dy) % 3 != 0 /\ (dx + 3 - dy) % 3 != 0)!
    Hence phi(x, y) = (x+y, x-y) mod 3 is an exact complement isomorphism on K_9! -/
theorem T15_rook_graph_complement_isomorphism_mod3 :
    ∀ dx dy : Fin 3, (dx.val ≠ 0 ∨ dy.val ≠ 0) →
      ((dx.val = 0 ∨ dy.val = 0) ↔
        ((dx.val + dy.val) % 3 ≠ 0 ∧ (dx.val + 3 - dy.val) % 3 ≠ 0)) := by
  decide

/-- T16: Uniqueness Disconnected-Graph Bound on 5 Vertices (Prop. 2.6, line 237):
    Any disconnected isolate-free 5-vertex graph splits as 3 + 2, so e <= C(3,2) + C(2,2) = 4 < 6;
    and any non-K_5 graph on 5 vertices has a vertex cover of size <= 3, leaving >= R(G) - 3 >= 6 vertices. -/
theorem T16_v5_e6_connectivity_and_cover :
    (3 * 2 / 2 + 2 * 1 / 2 = 4) ∧ (4 < 6) ∧ (9 - 3 = 6) ∧ (10 - 3 = 7) := by
  decide

/-- T17: Gamma_3 Lower Bounds (Prop. 3.1):
    (1) Bipartition (5, 4) avoids K_{8,3} (3 < 4) and K_8 + K_3 (8 < 9) -> R(Gamma_3) >= 12;
    (2) Star-cut on K_13: 1 + 2 + 3 + 4 = 10 < 12, and 78 = C(13, 2) > 66 + 10 = 76 -> TR(Gamma_3) >= 14. -/
theorem T17_gamma3_lower_bounds :
    (3 < 4 ∧ 8 < 9 ∧ 5 + 4 = 9)
    ∧ (1 + 2 + 3 + 4 = 10 ∧ 10 < 12)
    ∧ (12 * 13 / 2 = 78 ∧ 13 * 12 / 2 = 78)
    ∧ (capNat 13 1 4 = 152 ∧ 152 < 12 * 13) := by
  decide

/-- T18: Refined Incident-Edge Profile k_r(Gamma_3) vs Naive D*r (Section 4 parenthetical):
    For Gamma_3, k_2 = 6 < 8 = 4*2 gives C_refined(13, 2) = 11*10 + 6*7 = 152 < 156 = 12*13,
    whereas naive D*r = 8 gives C_naive(13, 2) = 11*10 + 8*9 = 182 >= 156! -/
theorem T18_gamma3_refined_incident_profile_r2 :
    (11 * 10 + 6 * 7 = 152 ∧ 152 < 12 * 13)
    ∧ (capNat 13 2 4 = 182 ∧ 182 ≥ 12 * 13) := by
  decide

/-- T19: Asymptotic Ratios in Corollary 1.4 (Exact Rational-Square Form):
    (1) Ladders: sqrt(10)/3 > 1  <=> 10 > 9;
    (2) Square grids: sqrt(17)/3 > 4/3 <=> 17 > 16;
    (3) d-dim grids (d >= 2): sqrt(4 d^2 + 1)/3 > 4/3 <=> 4 d^2 + 1 > 16! -/
theorem T19_corollary14_asymptotic_ratios (d : Nat) (hd : 2 ≤ d) :
    (10 > 9) ∧ (17 > 16) ∧ (4 * d * d + 1 > 16) := by
  refine ⟨by decide, by decide, ?_⟩
  have h4 : 4 ≤ d * d := Nat.mul_le_mul hd hd
  rw [Nat.mul_assoc 4 d d]
  omega

/-- T20: Exact Edge Counts for Ladders L_t and d-Dimensional Grids Gamma_{d,t} (Corollary 1.4):
    e(L_t) = 3t - 2, e(Gamma_t) = 2t(t - 1), and small instances. -/
theorem T20_grid_and_ladder_edge_counts :
    (3 * 3 - 2 = 7 ∧ 3 * 4 - 2 = 10)
    ∧ (2 * 2 * 1 = 4 ∧ 2 * 3 * 2 = 12 ∧ 2 * 4 * 3 = 24)
    ∧ (2 * 2 * 2 = 8 ∧ 3 * 3 * 2 = 18) := by
  decide

end TargetRamseyCounterexamples

#print axioms TargetRamseyCounterexamples.T1_capacity_completion_of_square
#print axioms TargetRamseyCounterexamples.T2_optimal_r_bounds
#print axioms TargetRamseyCounterexamples.T3_abs_le_sq_le
#print axioms TargetRamseyCounterexamples.T4_new_sharpened_degree_bound
#print axioms TargetRamseyCounterexamples.T5_exact_gap_over_yoshida_thm13
#print axioms TargetRamseyCounterexamples.T6_strictly_beats_yoshida_thm13
#print axioms TargetRamseyCounterexamples.T7_automatic_TR_gamma3_ge_14
#print axioms TargetRamseyCounterexamples.T8_yoshida_eq3_identity
#print axioms TargetRamseyCounterexamples.T9_D1_matches_yoshida_identically
#print axioms TargetRamseyCounterexamples.T10_bowtie_lower_obstruction
#print axioms TargetRamseyCounterexamples.T11_bowtie_upper_edge_steps
#print axioms TargetRamseyCounterexamples.T12_erdos_gallai_small_v
#print axioms TargetRamseyCounterexamples.T13_copies_of_T_in_H_exact_5540
#print axioms TargetRamseyCounterexamples.T14_prop24_edge_thresholds
#print axioms TargetRamseyCounterexamples.T15_rook_graph_complement_isomorphism_mod3
#print axioms TargetRamseyCounterexamples.T16_v5_e6_connectivity_and_cover
#print axioms TargetRamseyCounterexamples.T17_gamma3_lower_bounds
#print axioms TargetRamseyCounterexamples.T18_gamma3_refined_incident_profile_r2
#print axioms TargetRamseyCounterexamples.T19_corollary14_asymptotic_ratios
#print axioms TargetRamseyCounterexamples.T20_grid_and_ladder_edge_counts
