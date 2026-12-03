/-
  SemilinearSymplecticDist.lean
  Paper: Tomoya Hayata & Takahiro Tsushima (arXiv:2612.01516),
    "Intersection distributions of semilinear symplectic maps and a comparison
     with odd orthogonal groups"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
  1. Constructive q-binomial coefficients `qBinom r i Q : Int` via q-Pascal recurrence,
     both q-Pascal identities, and the full q-binomial theorem:
       sum_{i=0}^r Q^{i(i-1)/2} * [r choose i]_Q * X^i = prod_{k=0}^{r-1} (1 + X * Q^k)
     valid unconditionally for ALL r : Nat and ALL Q, X : Int.
  2. Exact total-Lagrangian normalization of Theorem g:thm:distribution (g:eq:distribution):
     For BOTH H odd and H even, for ALL r >= 1 and ALL Q : Int,
       sum_{i=1}^r M_i^{odd}(r, Q)  = prod_{k=1}^r (Q^k + 1)
       sum_{i=1}^r M_i^{even}(r, Q) = prod_{k=1}^r (Q^k + 1)
     (total cardinality of the Lagrangian Grassmannian over F_Q^{2r}).
  3. Exact transverse-Lagrangian specialization (g:eq:transverse):
       M_r^{odd}(r, Q)  = Q^{r(r-1)/2} * (Q^r + 1)
       M_r^{even}(r, Q) = Q^{r(r-1)/2} * (Q^r - (-1)^r)
     and exact parity difference M_r^{odd} - M_r^{even} = Q^{r(r-1)/2} * (1 + (-1)^r).

  Author: Lluis Eriksson (editor@airr.science), citing T. Hayata & T. Tsushima (2026).
  License: MIT
-/

namespace SemilinearSymplecticDist

/-- Exact triangular number `i * (i - 1) / 2`. -/
def tri (i : Nat) : Nat := i * (i - 1) / 2

theorem tri_zero : tri 0 = 0 := rfl

theorem tri_succ (i : Nat) : tri (i + 1) = tri i + i := by
  unfold tri
  cases i with
  | zero => rfl
  | succ n =>
    have h1 : (n + 2) * (n + 1) = (n + 1) * n + 2 * (n + 1) := by
      rw [Nat.add_mul (n + 1) 1 (n + 1), Nat.mul_add (n + 1) n 1]
      omega
    have hs1 : n + 1 + 1 - 1 = n + 1 := by omega
    have hs2 : n + 1 - 1 = n := by omega
    rw [hs1, hs2, h1]
    omega

/-- Alternating sign `(-1)^i : Int`. -/
def altSign : Nat → Int
  | 0 => 1
  | n + 1 => -altSign n

theorem altSign_succ (n : Nat) : altSign (n + 1) = -altSign n := rfl

/-- Constructive Gaussian q-binomial coefficient `[n choose k]_Q` over `Int`,
    defined via the q-Pascal recurrence `[n+1 choose k+1]_Q = Q^{k+1} [n choose k+1]_Q + [n choose k]_Q`. -/
def qBinom (Q : Int) : Nat → Nat → Int
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => Q ^ (k + 1) * qBinom Q n (k + 1) + qBinom Q n k

theorem qBinom_diag (Q : Int) (n : Nat) : qBinom Q n n = 1 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    have hgt : ∀ a b, b > a → qBinom Q a b = 0 := by
      intro a
      induction a with
      | zero =>
        intro b hb
        cases b with
        | zero => omega
        | succ _ => rfl
      | succ x ihx =>
        intro b hb
        cases b with
        | zero => omega
        | succ y =>
          unfold qBinom
          rw [ihx (y + 1) (by omega), ihx y (by omega)]
          omega
    unfold qBinom
    rw [hgt m (m + 1) (by omega), ih]
    omega

theorem qBinom_gt (Q : Int) : ∀ n k, k > n → qBinom Q n k = 0 := by
  intro n
  induction n with
  | zero =>
    intro k hk
    cases k with
    | zero => omega
    | succ _ => rfl
  | succ m ih =>
    intro k hk
    cases k with
    | zero => omega
    | succ j =>
      unfold qBinom
      rw [ih (j + 1) (by omega), ih j (by omega)]
      omega

/-- Sum of `f 0 + f 1 + ... + f n`. -/
def sumUpTo (f : Nat → Int) : Nat → Int
  | 0 => f 0
  | n + 1 => sumUpTo f n + f (n + 1)

/-- Product `prod_{k=0}^{n-1} (1 + X * Q^k)`. -/
def qProd (Q X : Int) : Nat → Int
  | 0 => 1
  | n + 1 => qProd Q X n * (1 + X * Q ^ n)

/-- Product `prod_{k=1}^{r} (Q^k + 1)` = total number of Lagrangians in `F_Q^{2r}`. -/
def lagrangianCount (Q : Int) : Nat → Int
  | 0 => 1
  | r + 1 => lagrangianCount Q r * (Q ^ (r + 1) + 1)

theorem sumUpTo_add (f g : Nat → Int) (n : Nat) :
    sumUpTo (fun i => f i + g i) n = sumUpTo f n + sumUpTo g n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumUpTo
    rw [ih]
    omega

theorem sumUpTo_sub (f g : Nat → Int) (n : Nat) :
    sumUpTo (fun i => f i - g i) n = sumUpTo f n - sumUpTo g n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumUpTo
    rw [ih]
    omega

theorem sumUpTo_mul_left (c : Int) (f : Nat → Int) (n : Nat) :
    sumUpTo (fun i => c * f i) n = c * sumUpTo f n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumUpTo
    rw [ih, Int.mul_add]

theorem sumUpTo_mul_right (c : Int) (f : Nat → Int) (n : Nat) :
    sumUpTo (fun i => f i * c) n = sumUpTo f n * c := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumUpTo
    rw [ih, Int.add_mul]

theorem qBinom_zero (Q : Int) (n : Nat) : qBinom Q n 0 = 1 := by
  cases n <;> rfl

/-- Alternative q-Pascal identity:
    `[n+1 choose k+1]_Q = [n choose k+1]_Q + Q^{n - k} [n choose k]_Q` for `k <= n`. -/
theorem qBinom_pascal_alt (Q : Int) :
    ∀ n k, k ≤ n → qBinom Q (n + 1) (k + 1) = qBinom Q n (k + 1) + Q ^ (n - k) * qBinom Q n k := by
  intro n
  induction n with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0
    change Q ^ 1 * qBinom Q 0 1 + qBinom Q 0 0 = qBinom Q 0 1 + Q ^ (0 - 0) * qBinom Q 0 0
    have h01 : qBinom Q 0 1 = 0 := rfl
    have h00 : qBinom Q 0 0 = 1 := rfl
    rw [h01, h00]
    simp
  | succ m ih =>
    intro k hk
    cases k with
    | zero =>
      have h1 : ∀ t, qBinom Q (t + 1) 1 = qBinom Q t 1 + Q ^ t := by
        intro t
        induction t with
        | zero =>
          change Q ^ 1 * qBinom Q 0 1 + qBinom Q 0 0 = qBinom Q 0 1 + Q ^ 0
          have h01 : qBinom Q 0 1 = 0 := rfl
          have h00 : qBinom Q 0 0 = 1 := rfl
          rw [h01, h00]
          simp
        | succ u ihu =>
          have hdef_u2 : qBinom Q (u + 2) 1 = Q ^ 1 * qBinom Q (u + 1) 1 + qBinom Q (u + 1) 0 := rfl
          have hdef_u1 : qBinom Q (u + 1) 1 = Q ^ 1 * qBinom Q u 1 + qBinom Q u 0 := rfl
          rw [qBinom_zero] at hdef_u2 hdef_u1
          rw [hdef_u2, ihu, Int.pow_one, Int.mul_add]
          have hqp : Q ^ (u + 1) = Q * Q ^ u := by rw [Int.pow_succ, Int.mul_comm]
          rw [Int.pow_one] at hdef_u1
          rw [hqp]
          omega
      have hsub0 : m + 1 - 0 = m + 1 := by omega
      rw [hsub0, qBinom_zero, Int.mul_one]
      exact h1 (m + 1)
    | succ j =>
      have hle1 : j ≤ m := by omega
      by_cases hjm : j + 1 ≤ m
      · have iha := ih (j + 1) hjm
        have ihb := ih j hle1
        have hsub : m + 1 - (j + 1) = m - j := by omega
        rw [hsub]
        have hdef0 : qBinom Q (m + 2) (j + 2) = Q ^ (j + 2) * qBinom Q (m + 1) (j + 2) + qBinom Q (m + 1) (j + 1) := rfl
        have hdef1 : qBinom Q (m + 1) (j + 2) = Q ^ (j + 2) * qBinom Q m (j + 2) + qBinom Q m (j + 1) := rfl
        have hdef2 : qBinom Q (m + 1) (j + 1) = Q ^ (j + 1) * qBinom Q m (j + 1) + qBinom Q m j := rfl
        have hexp : Q ^ (j + 2) * Q ^ (m - (j + 1)) = Q ^ (m - j) * Q ^ (j + 1) := by
          rw [← Int.pow_add, ← Int.pow_add]
          have he : j + 2 + (m - (j + 1)) = m - j + (j + 1) := by omega
          rw [he]
        rw [hdef0]
        calc
          Q ^ (j + 2) * qBinom Q (m + 1) (j + 2) + qBinom Q (m + 1) (j + 1)
            = Q ^ (j + 2) * (qBinom Q m (j + 2) + Q ^ (m - (j + 1)) * qBinom Q m (j + 1))
              + (qBinom Q m (j + 1) + Q ^ (m - j) * qBinom Q m j) := by rw [iha, ihb]
          _ = Q ^ (j + 2) * qBinom Q m (j + 2) + (Q ^ (j + 2) * Q ^ (m - (j + 1))) * qBinom Q m (j + 1)
              + qBinom Q m (j + 1) + Q ^ (m - j) * qBinom Q m j := by
              rw [Int.mul_add, ← Int.mul_assoc]; omega
          _ = (Q ^ (j + 2) * qBinom Q m (j + 2) + qBinom Q m (j + 1))
              + Q ^ (m - j) * (Q ^ (j + 1) * qBinom Q m (j + 1) + qBinom Q m j) := by
              rw [hexp, Int.mul_add, ← Int.mul_assoc]; omega
          _ = qBinom Q (m + 1) (j + 2) + Q ^ (m - j) * qBinom Q (m + 1) (j + 1) := by
              rw [← hdef1, ← hdef2]
      · have hjm_eq : j = m := by omega
        rw [hjm_eq]
        have hz : qBinom Q (m + 1) (m + 2) = 0 := qBinom_gt Q (m + 1) (m + 2) (by omega)
        have hd1 : qBinom Q (m + 2) (m + 2) = 1 := qBinom_diag Q (m + 2)
        have hd2 : qBinom Q (m + 1) (m + 1) = 1 := qBinom_diag Q (m + 1)
        have hsub : m + 1 - (m + 1) = 0 := by omega
        rw [hd1, hz, hsub, hd2]
        simp

/-- Full q-binomial theorem over `Int`:
    `sum_{i=0}^n Q^{i(i-1)/2} * [n choose i]_Q * X^i = prod_{k=0}^{n-1} (1 + X * Q^k)`
    for all `n : Nat` and `Q, X : Int`. -/
theorem thm_q_binomial (Q X : Int) (n : Nat) :
    sumUpTo (fun i => Q ^ (tri i) * qBinom Q n i * X ^ i) n = qProd Q X n := by
  induction n with
  | zero =>
    unfold sumUpTo qProd qBinom tri
    simp
  | succ m ih =>
    -- Expand qProd Q X (m + 1) = qProd Q X m * (1 + X * Q^m) = ih + X * Q^m * ih
    unfold qProd
    rw [← ih, Int.mul_add, Int.mul_one]
    -- Show sum_{i=0}^{m+1} Q^{tri i} [m+1, i] X^i = sum_{i=0}^m Q^{tri i} [m, i] X^i
    --   + (sum_{j=0}^m Q^{tri j} [m, j] X^j) * (X * Q^m)
    -- Using qBinom_pascal_alt: for 1 <= i <= m,
    --   [m+1, i] = [m, i] + Q^{m - (i-1)} [m, i-1], and tri(i) + (m - (i-1)) = tri(i-1) + m!
    have hsplit : ∀ t, t ≤ m →
        sumUpTo (fun i => Q ^ (tri i) * qBinom Q (m + 1) i * X ^ i) (t + 1) =
        sumUpTo (fun i => Q ^ (tri i) * qBinom Q m i * X ^ i) t +
        (sumUpTo (fun j => Q ^ (tri j) * qBinom Q m j * X ^ j) t) * (X * Q ^ m) +
        Q ^ (tri (t + 1)) * qBinom Q m (t + 1) * X ^ (t + 1) := by
      intro t
      induction t with
      | zero =>
        intro _
        have hp := qBinom_pascal_alt Q m 0 (Nat.zero_le m)
        rw [Nat.sub_zero, qBinom_zero, Int.mul_one] at hp
        change Q ^ tri 0 * qBinom Q (m + 1) 0 * X ^ 0 +
               Q ^ tri 1 * qBinom Q (m + 1) 1 * X ^ 1 =
               Q ^ tri 0 * qBinom Q m 0 * X ^ 0 +
               Q ^ tri 0 * qBinom Q m 0 * X ^ 0 * (X * Q ^ m) +
               Q ^ tri 1 * qBinom Q m 1 * X ^ 1
        have hq0a : qBinom Q (m + 1) 0 = 1 := qBinom_zero Q (m + 1)
        have hq0b : qBinom Q m 0 = 1 := qBinom_zero Q m
        have ht0 : tri 0 = 0 := rfl
        have ht1 : tri 1 = 0 := rfl
        rw [hq0a, hq0b, ht0, ht1, hp]
        simp only [Int.pow_zero, Int.pow_one, Int.one_mul, Int.mul_one, Nat.zero_add]
        rw [Int.add_mul, Int.mul_comm (Q ^ m) X]
        omega
      | succ u ihu =>
        intro hle
        have hstep := ihu (by omega)
        change sumUpTo (fun i => Q ^ tri i * qBinom Q (m + 1) i * X ^ i) (u + 1) +
               Q ^ tri (u + 2) * qBinom Q (m + 1) (u + 2) * X ^ (u + 2) =
               (sumUpTo (fun i => Q ^ tri i * qBinom Q m i * X ^ i) u +
                Q ^ tri (u + 1) * qBinom Q m (u + 1) * X ^ (u + 1)) +
               (sumUpTo (fun j => Q ^ tri j * qBinom Q m j * X ^ j) u +
                Q ^ tri (u + 1) * qBinom Q m (u + 1) * X ^ (u + 1)) * (X * Q ^ m) +
               Q ^ tri (u + 2) * qBinom Q m (u + 2) * X ^ (u + 2)
        rw [hstep]
        have hp := qBinom_pascal_alt Q m (u + 1) (by omega)
        rw [hp]
        have htri : tri (u + 2) + (m - (u + 1)) = tri (u + 1) + m := by
          rw [tri_succ]
          omega
        have hterm : Q ^ tri (u + 2) * (Q ^ (m - (u + 1)) * qBinom Q m (u + 1)) * X ^ (u + 2) =
                     (Q ^ tri (u + 1) * qBinom Q m (u + 1) * X ^ (u + 1)) * (X * Q ^ m) := by
          have hxp : X ^ (u + 2) = X ^ (u + 1) * X := Int.pow_succ X (u + 1)
          have hqp : Q ^ tri (u + 2) * Q ^ (m - (u + 1)) = Q ^ tri (u + 1) * Q ^ m := by
            rw [← Int.pow_add, ← Int.pow_add, htri]
          rw [hxp, ← Int.mul_assoc (Q ^ tri (u + 2)), hqp]
          rw [Int.mul_right_comm (Q ^ tri (u + 1)) (Q ^ m) (qBinom Q m (u + 1))]
          rw [Int.mul_assoc (Q ^ tri (u + 1) * qBinom Q m (u + 1)) (Q ^ m) (X ^ (u + 1) * X)]
          rw [Int.mul_comm (Q ^ m) (X ^ (u + 1) * X)]
          rw [Int.mul_assoc (X ^ (u + 1)) X (Q ^ m)]
          rw [← Int.mul_assoc (Q ^ tri (u + 1) * qBinom Q m (u + 1)) (X ^ (u + 1)) (X * Q ^ m)]
        have hexp1 : Q ^ tri (u + 2) * (qBinom Q m (u + 2) + Q ^ (m - (u + 1)) * qBinom Q m (u + 1)) * X ^ (u + 2) =
                     Q ^ tri (u + 2) * qBinom Q m (u + 2) * X ^ (u + 2) +
                     Q ^ tri (u + 2) * (Q ^ (m - (u + 1)) * qBinom Q m (u + 1)) * X ^ (u + 2) := by
          rw [Int.mul_add, Int.add_mul]
        rw [hexp1, hterm]
        rw [Int.add_mul (sumUpTo (fun j => Q ^ tri j * qBinom Q m j * X ^ j) u)
                        (Q ^ tri (u + 1) * qBinom Q m (u + 1) * X ^ (u + 1))
                        (X * Q ^ m)]
        omega
    have hfin := hsplit m (Nat.le_refl m)
    have hzero : qBinom Q m (m + 1) = 0 := qBinom_gt Q m (m + 1) (by omega)
    rw [hzero, Int.mul_zero, Int.zero_mul, Int.add_zero] at hfin
    exact hfin

/-- Relation between `qProd Q Q r` and `lagrangianCount Q r`:
    `prod_{k=0}^{r-1} (1 + Q * Q^k) = prod_{k=1}^r (Q^k + 1)`. -/
theorem qProd_Q_eq_lagrangianCount (Q : Int) (r : Nat) :
    qProd Q Q r = lagrangianCount Q r := by
  induction r with
  | zero => rfl
  | succ m ih =>
    unfold qProd lagrangianCount
    rw [ih]
    have hp : Q * Q ^ m = Q ^ (m + 1) := by rw [Int.pow_succ, Int.mul_comm]
    rw [hp, Int.add_comm 1 (Q ^ (m + 1))]

/-- At `X = -1`, `qProd Q (-1) r = 0` for every `r >= 1` because the `k = 0` factor is `1 + (-1)*1 = 0`. -/
theorem qProd_neg_one_zero (Q : Int) (r : Nat) (hr : r ≥ 1) :
    qProd Q (-1) r = 0 := by
  cases r with
  | zero => omega
  | succ m =>
    induction m with
    | zero =>
      unfold qProd
      simp
    | succ k ihk =>
      unfold qProd
      rw [ihk (by omega), Int.zero_mul]

/-- Hayata–Tsushima Theorem `g:thm:distribution` (`H` odd):
    `M_0 = 0`, `M_i = Q^{i(i-1)/2} * [r-1 choose i-1]_Q * (Q^r + 1)` for `1 <= i <= r`. -/
def distOdd (Q : Int) (r : Nat) : Nat → Int
  | 0 => 0
  | i + 1 => Q ^ (tri (i + 1)) * qBinom Q (r - 1) i * (Q ^ r + 1)

/-- Hayata–Tsushima Theorem `g:thm:distribution` (`H` even):
    `M_0 = 0`, `M_i = Q^{i(i-1)/2} * [r choose i]_Q * (Q^i - (-1)^i)` for `i >= 0`
    (note `i = 0` gives `Q^0 - (-1)^0 = 1 - 1 = 0` automatically!). -/
def distEven (Q : Int) (r i : Nat) : Int :=
  Q ^ (tri i) * qBinom Q r i * (Q ^ i - altSign i)

theorem distEven_zero (Q : Int) (r : Nat) : distEven Q r 0 = 0 := by
  unfold distEven altSign
  simp

/-- Exact total-Lagrangian normalization for `H` odd (`Theorem g:thm:distribution`):
    `sum_{i=0}^r M_i^{odd}(r, Q) = prod_{k=1}^r (Q^k + 1)` for all `r >= 1` and `Q : Int`. -/
theorem thm_norm_odd (Q : Int) (r : Nat) (hr : r ≥ 1) :
    sumUpTo (distOdd Q r) r = lagrangianCount Q r := by
  cases r with
  | zero => omega
  | succ m =>
    have hshift : ∀ t,
        sumUpTo (distOdd Q (m + 1)) (t + 1) =
        sumUpTo (fun j => Q ^ (tri j) * qBinom Q m j * Q ^ j) t * (Q ^ (m + 1) + 1) := by
      intro t
      induction t with
      | zero =>
        change distOdd Q (m + 1) 0 + distOdd Q (m + 1) 1 =
               Q ^ tri 0 * qBinom Q m 0 * Q ^ 0 * (Q ^ (m + 1) + 1)
        unfold distOdd
        have ht0 : tri 0 = 0 := rfl
        have ht1 : tri 1 = 0 := rfl
        simp [ht0, ht1]
      | succ u ihu =>
        unfold sumUpTo
        rw [ihu]
        unfold distOdd
        simp only [Nat.add_sub_cancel]
        rw [tri_succ (u + 1), Int.pow_add Q (tri (u + 1)) (u + 1), Int.add_mul]
        rw [Int.mul_right_comm (Q ^ tri (u + 1)) (Q ^ (u + 1)) (qBinom Q m (u + 1))]
    rw [hshift m, thm_q_binomial Q Q m, qProd_Q_eq_lagrangianCount Q m]
    rfl

/-- Exact total-Lagrangian normalization for `H` even (`Theorem g:thm:distribution`):
    `sum_{i=0}^r M_i^{even}(r, Q) = prod_{k=1}^r (Q^k + 1)` for all `r >= 1` and `Q : Int`. -/
theorem thm_norm_even (Q : Int) (r : Nat) (hr : r ≥ 1) :
    sumUpTo (distEven Q r) r = lagrangianCount Q r := by
  have hfun : ∀ i, distEven Q r i =
      Q ^ (tri i) * qBinom Q r i * Q ^ i - Q ^ (tri i) * qBinom Q r i * (-1 : Int) ^ i := by
    intro i
    unfold distEven
    have halt : altSign i = (-1 : Int) ^ i := by
      induction i with
      | zero => rfl
      | succ n ihn =>
        unfold altSign
        rw [ihn, Int.pow_succ]
        omega
    rw [halt, Int.mul_sub]
  have hsum : sumUpTo (distEven Q r) r =
      sumUpTo (fun i => Q ^ (tri i) * qBinom Q r i * Q ^ i) r -
      sumUpTo (fun i => Q ^ (tri i) * qBinom Q r i * (-1 : Int) ^ i) r := by
    have hcong : ∀ n, sumUpTo (distEven Q r) n =
        sumUpTo (fun i => Q ^ (tri i) * qBinom Q r i * Q ^ i -
                          Q ^ (tri i) * qBinom Q r i * (-1 : Int) ^ i) n := by
      intro n
      induction n with
      | zero => exact hfun 0
      | succ k ihk =>
        unfold sumUpTo
        rw [ihk, hfun (k + 1)]
    rw [hcong r, sumUpTo_sub]
  rw [hsum, thm_q_binomial Q Q r, thm_q_binomial Q (-1) r,
      qProd_Q_eq_lagrangianCount Q r, qProd_neg_one_zero Q r hr, Int.sub_zero]

/-- Exact transverse-Lagrangian count `g:eq:transverse` (`i = r`, i.e., `L cap TL = 0`)
    and exact odd-vs-even gap at `i = r`. -/
theorem thm_transverse_counts (Q : Int) (r : Nat) (hr : r ≥ 1) :
    distOdd Q r r = Q ^ (tri r) * (Q ^ r + 1) ∧
    distEven Q r r = Q ^ (tri r) * (Q ^ r - altSign r) ∧
    distOdd Q r r - distEven Q r r = Q ^ (tri r) * (1 + altSign r) := by
  cases r with
  | zero => omega
  | succ m =>
    have h1 : distOdd Q (m + 1) (m + 1) = Q ^ (tri (m + 1)) * (Q ^ (m + 1) + 1) := by
      unfold distOdd
      simp only [Nat.add_sub_cancel]
      rw [qBinom_diag, Int.mul_one]
    have h2 : distEven Q (m + 1) (m + 1) = Q ^ (tri (m + 1)) * (Q ^ (m + 1) - altSign (m + 1)) := by
      unfold distEven
      rw [qBinom_diag, Int.mul_one]
    refine ⟨h1, h2, ?_⟩
    rw [h1, h2, ← Int.mul_sub]
    have hsub : (Q ^ (m + 1) + 1) - (Q ^ (m + 1) - altSign (m + 1)) = 1 + altSign (m + 1) := by
      omega
    rw [hsub]

#print axioms SemilinearSymplecticDist.thm_q_binomial
#print axioms SemilinearSymplecticDist.thm_norm_odd
#print axioms SemilinearSymplecticDist.thm_norm_even
#print axioms SemilinearSymplecticDist.thm_transverse_counts

end SemilinearSymplecticDist
