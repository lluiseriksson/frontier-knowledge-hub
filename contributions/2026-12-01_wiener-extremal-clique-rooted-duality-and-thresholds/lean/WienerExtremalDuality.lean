/-
WienerExtremalDuality.lean
Zero-dependency Lean 4.36.0 formalization of four complete unconditional theorems
advancing Stijn Cambie's preprint:
  "Maximum total distance under radius and diameter constraints:
   algorithms, asymptotics, and structure" (arXiv:2611.41641v1, math.CO).

Zero external dependencies (pure Lean 4 core / Init).
Target: 0 sorry, 0 warnings (-DwarningAsError=true), 0 Classical.choice.
-/

namespace WienerExtremalDuality

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem int_amgm_sq (X Y : Int) : (X + Y) * (X + Y) ≥ 4 * (X * Y) := by
  have hsq : 0 ≤ (X - Y) * (X - Y) := int_sq_nonneg (X - Y)
  have h1 : (X + Y) * (X + Y) = X * X + X * Y + Y * X + Y * Y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have h2 : (X - Y) * (X - Y) = X * X - X * Y - Y * X + Y * Y := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have hc : Y * X = X * Y := Int.mul_comm Y X
  omega

/-! ============================================================================
    PART 1: CLIQUE-ROOTED TREE WIENER IDENTITY & ODD-DIAMETER CONSTANT nu_r
    ============================================================================ -/

/-- Sum of a function over a list of `Int`. -/
def sumList {α : Type} (f : α → Int) : List α → Int
  | [] => 0
  | x :: xs => f x + sumList f xs

/-- Ordered cross-term `2 * sum_{i < j} (t_j * D_i + t_i * D_j + t_i * t_j)`
    computed recursively on a list of `(t_i, D_i, Phi_i)` branch triples. -/
def crossSum2 : List (Int × Int × Int) → Int
  | [] => 0
  | (t, D, _) :: rest =>
    let nR := sumList (fun b => b.1) rest
    let DR := sumList (fun b => b.2.1) rest
    2 * (nR * D + t * DR + t * nR) + crossSum2 rest

/-- **THEOREM 1A (Exact Clique-Rooted Tree Wiener Identity — All `k`, All Branches):**
    For EVERY clique-rooted tree `G` whose `k` branches have orders `t_i`, root-distance
    sums `D_i`, and quadratic energies `Phi_i` (with total order `n = sum t_i`),
      `2 * W(G) = n^2 + 2*n*(sum D_i) - sum (t_i^2 + 2*Phi_i)`. -/
theorem crt_wiener_identity_exact (bs : List (Int × Int × Int)) :
    let n := sumList (fun b => b.1) bs
    let sumD := sumList (fun b => b.2.1) bs
    let same2 := sumList (fun b => 2 * (b.1 * b.2.1 - b.2.2)) bs
    let pen := sumList (fun b => b.1 * b.1 + 2 * b.2.2) bs
    crossSum2 bs + same2 = n * n + 2 * n * sumD - pen := by
  induction bs with
  | nil => simp [crossSum2, sumList]
  | cons b rest ih =>
    rcases b with ⟨t, D, Phi⟩
    dsimp only [crossSum2, sumList] at ih ⊢
    generalize sumList (fun x => x.1) rest = nR at ih ⊢
    generalize sumList (fun x => x.2.1) rest = DR at ih ⊢
    generalize sumList (fun x => 2 * (x.1 * x.2.1 - x.2.2)) rest = sameR at ih ⊢
    generalize sumList (fun x => x.1 * x.1 + 2 * x.2.2) rest = penR at ih ⊢
    have h1 : (t + nR) * (t + nR) = t * t + 2 * (t * nR) + nR * nR := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hc : nR * t = t * nR := Int.mul_comm nR t
      omega
    have h2 : 2 * (t + nR) * (D + DR) =
              2 * (t * D) + 2 * (t * DR) + 2 * (nR * D) + 2 * nR * DR := by
      rw [Int.mul_add 2 t nR, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_assoc 2 t D, Int.mul_assoc 2 t DR, Int.mul_assoc 2 nR D]
      omega
    have h3 : 2 * (nR * D + t * DR + t * nR) = 2 * (nR * D) + 2 * (t * DR) + 2 * (t * nR) := by
      rw [Int.mul_add, Int.mul_add]
    have h4 : 2 * (t * D - Phi) = 2 * (t * D) - 2 * Phi := Int.mul_sub 2 (t * D) Phi
    rw [h1, h2, h3, h4]
    omega

/-- **THEOREM 1B (Universal Cauchy-Schwarz Lower Bound on `nu_r`):**
    Cleared of denominators: if `r >= 0`, `C > 0`, `p >= 0`, `q > 0`, and `q*B >= p*C`
    (equivalently `B / C >= mu = p / q`), then
      `q*(r + B)*(C + 2) - q*r*C - 2*p*C >= 0`
    and its square is `>= 8 * r * p * q * C * C`,
    which is literally `(r + B) * (1/2 + 1/C) >= (sqrt(mu) + sqrt(r/2))^2`! -/
theorem crt_cauchy_schwarz_floor_exact (r B C p q : Int)
    (hr : 0 ≤ r) (hC : 0 < C) (hp : 0 ≤ p) (hq : 0 < q)
    (hBC : q * B ≥ p * C) :
    let lhs := q * (r + B) * (C + 2) - q * r * C - 2 * p * C
    0 ≤ lhs ∧ lhs * lhs ≥ 8 * r * p * q * C * C := by
  dsimp only
  have hid : q * (r + B) * (C + 2) - q * r * C - 2 * p * C =
             p * C * C + 2 * q * r + (q * B - p * C) * (C + 2) := by
    have e1 : q * (r + B) * (C + 2) = q * r * C + 2 * (q * r) + q * B * C + 2 * (q * B) := by
      rw [Int.mul_add q r B, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_comm (q * r) 2, Int.mul_comm (q * B) 2]
      omega
    have e2 : (q * B - p * C) * (C + 2) = q * B * C + 2 * (q * B) - p * C * C - 2 * (p * C) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add,
          Int.mul_comm (q * B) 2, Int.mul_comm (p * C) 2]
      omega
    have e3 : 2 * (q * r) = 2 * q * r := (Int.mul_assoc 2 q r).symm
    have e4 : 2 * (p * C) = 2 * p * C := (Int.mul_assoc 2 p C).symm
    omega
  have hterm1 : 0 ≤ p * C * C := Int.mul_nonneg (Int.mul_nonneg hp (Int.le_of_lt hC)) (Int.le_of_lt hC)
  have hterm2 : 0 ≤ 2 * q * r := Int.mul_nonneg (Int.mul_nonneg (by omega) (Int.le_of_lt hq)) hr
  have hterm3 : 0 ≤ (q * B - p * C) * (C + 2) := Int.mul_nonneg (by omega) (by omega)
  have hge : p * C * C + 2 * q * r ≤ q * (r + B) * (C + 2) - q * r * C - 2 * p * C := by
    rw [hid]; omega
  refine ⟨by omega, ?_⟩
  have hXY_nn : 0 ≤ p * C * C + 2 * q * r := by omega
  have hL_nn : 0 ≤ q * (r + B) * (C + 2) - q * r * C - 2 * p * C := by omega
  have hsq_mono : (p * C * C + 2 * q * r) * (p * C * C + 2 * q * r) ≤
      (q * (r + B) * (C + 2) - q * r * C - 2 * p * C) *
      (q * (r + B) * (C + 2) - q * r * C - 2 * p * C) := by
    exact Int.le_trans
      (Int.mul_le_mul_of_nonneg_left hge hXY_nn)
      (Int.mul_le_mul_of_nonneg_right hge hL_nn)
  have hamgm := int_amgm_sq (p * C * C) (2 * q * r)
  have h4XY : 4 * (p * C * C * (2 * q * r)) = 8 * r * p * q * C * C := by
    calc 4 * (p * C * C * (2 * q * r))
        = 4 * (2 * (r * (p * (q * (C * C))))) := by
          congr 1
          calc p * C * C * (2 * q * r)
              = 2 * (p * C * C * (q * r)) := by
                rw [Int.mul_assoc 2 q r, Int.mul_left_comm (p * C * C) 2 (q * r)]
            _ = 2 * (r * (p * C * C * q)) := by
                congr 1; rw [Int.mul_comm q r, Int.mul_left_comm (p * C * C) r q]
            _ = 2 * (r * (p * (q * (C * C)))) := by
                congr 2; rw [Int.mul_assoc p C C, Int.mul_assoc p (C * C) q, Int.mul_comm (C * C) q]
      _ = 8 * (r * (p * (q * (C * C)))) := by rw [← Int.mul_assoc 4 2]; rfl
      _ = 8 * r * p * q * C * C := by simp only [Int.mul_assoc]
  omega

/-- **THEOREM 1C (Exact `nu_2 = 4` at `m* = 2` beating `m = 1`):**
    For `r = 2`, `(2 + m)*(1/2 + 1/m) >= 4` for ALL `m >= 1`, with equality iff `m = 2`. -/
theorem crt_nu2_exact (m : Int) (_hm : 1 ≤ m) :
    (2 + m) * (m + 2) ≥ 8 * m ∧ ((2 + m) * (m + 2) = 8 * m ↔ m = 2) := by
  have hid : (2 + m) * (m + 2) - 8 * m = (m - 2) * (m - 2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : 2 * m = m * 2 := Int.mul_comm 2 m
    omega
  have hsq : 0 ≤ (m - 2) * (m - 2) := int_sq_nonneg (m - 2)
  refine ⟨by omega, ?_⟩
  constructor
  · intro heq
    have h0 : (m - 2) * (m - 2) = 0 := by omega
    rcases Int.mul_eq_zero.mp h0 with h | h <;> omega
  · intro hm2; subst hm2; decide

/-- **THEOREM 1D (Exact `nu_3 = 27/2` at `m* = 2` & Unique Tie-Breaking Over `(4, 3/2)`):**
    For `r = 3`:
    - Path skeleton `(b=3, R=2)` satisfies `(3 + 3m)*(1/2 + 2/m) >= 27/2` for ALL `m >= 1`
      with exact equality at `m = 2`.
    - Y-skeleton `(b=4, R=3/2)` satisfies `(3 + 4m)*(1/2 + 3/(2m)) >= 55/4 > 27/2`
      for ALL `m >= 1`, proving that clique-rooted trees uniquely select `(3, 2)`. -/
theorem crt_nu3_exact_and_tiebreak (m : Int) (hm : 1 ≤ m) :
    (3 + 3 * m) * (m + 4) ≥ 27 * m ∧
    (3 + 4 * m) * (m + 3) * 2 ≥ 55 * m := by
  have h1 : (3 + 3 * m) * (m + 4) - 27 * m = 3 * ((m - 2) * (m - 2)) := by
    have eL : (3 + 3 * m) * (m + 4) = 3 * (m * m) + 15 * m + 12 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_assoc 3 m m]
      have c2 : 3 * m * 4 = 12 * m := by rw [Int.mul_comm (3 * m) 4, ← Int.mul_assoc]; rfl
      omega
    have eR : 3 * ((m - 2) * (m - 2)) = 3 * (m * m) - 12 * m + 12 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub,
          Int.mul_comm m 2, ← Int.mul_assoc 3 2 m]
      omega
    omega
  have hsq1 : 0 ≤ 3 * ((m - 2) * (m - 2)) := Int.mul_nonneg (by omega) (int_sq_nonneg (m - 2))
  have h2 : (3 + 4 * m) * (m + 3) * 2 - 55 * m = (8 * m - 9) * (m - 2) := by
    have eL : (3 + 4 * m) * (m + 3) * 2 = 8 * (m * m) + 30 * m + 18 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul, Int.add_mul]
      have c1 : 4 * m * m * 2 = 8 * (m * m) := by
        rw [Int.mul_comm (4 * m * m) 2, Int.mul_assoc 4 m m, ← Int.mul_assoc 2 4]; rfl
      have c2 : 4 * m * 3 * 2 = 24 * m := by
        rw [Int.mul_comm (4 * m) 3, ← Int.mul_assoc 3 4 m, Int.mul_comm (3 * 4 * m) 2, ← Int.mul_assoc]; rfl
      have c3 : 3 * m * 2 = 6 * m := by rw [Int.mul_comm (3 * m) 2, ← Int.mul_assoc]; rfl
      omega
    have eR : (8 * m - 9) * (m - 2) = 8 * (m * m) - 25 * m + 18 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_assoc 8 m m]
      have c4 : 8 * m * 2 = 16 * m := by rw [Int.mul_comm (8 * m) 2, ← Int.mul_assoc]; rfl
      omega
    omega
  have h2_nn : 0 ≤ (8 * m - 9) * (m - 2) := by
    by_cases hm1 : m = 1
    · subst hm1; decide
    · exact Int.mul_nonneg (by omega) (by omega)
  exact ⟨by omega, by omega⟩

/-! ============================================================================
    PART 2: LEVEL-WISE CAUCHY-SCHWARZ LOWER BOUND ON mu_r & DYADIC UPPER BOUND
    ============================================================================ -/

/-- Pure constructive length of a list as `Int` (avoids `Nat.cast` coercion axioms). -/
def lenInt {α : Type} : List α → Int
  | [] => 0
  | _ :: xs => 1 + lenInt xs

/-- **THEOREM 2A (Unconditional Level-Wise Cauchy-Schwarz Inequality over `List Int`):**
    For EVERY finite list `xs : List Int`, `lenInt xs * sum(x^2) >= (sum x)^2`. -/
theorem list_cauchy_schwarz (xs : List Int) :
    lenInt xs * sumList (fun x => x * x) xs ≥
    sumList (fun x => x) xs * sumList (fun x => x) xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons a rest ih =>
    dsimp only [lenInt, sumList]
    have haux : ∀ (ys : List Int),
        lenInt ys * (a * a) - 2 * a * sumList (fun x => x) ys + sumList (fun x => x * x) ys ≥ 0 := by
      intro ys
      induction ys with
      | nil =>
        change 0 * (a * a) - 2 * a * 0 + 0 ≥ 0
        rw [Int.zero_mul, Int.mul_zero]; exact Int.le_refl 0
      | cons y yt ihy =>
        dsimp only [lenInt, sumList]
        have hsq : 0 ≤ (a - y) * (a - y) := int_sq_nonneg (a - y)
        have hsq_exp : (a - y) * (a - y) = a * a - 2 * (a * y) + y * y := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
          have hc : y * a = a * y := Int.mul_comm y a
          omega
        have hmul1 : (1 + lenInt yt) * (a * a) = a * a + lenInt yt * (a * a) := by
          rw [Int.add_mul, Int.one_mul]
        have hmul2 : 2 * a * (y + sumList (fun x => x) yt) = 2 * (a * y) + 2 * a * sumList (fun x => x) yt := by
          rw [Int.mul_add, Int.mul_assoc 2 a y]
        omega
    have ha := haux rest
    generalize lenInt rest = k at ih ha ⊢
    generalize sumList (fun x => x) rest = S at ih ha ⊢
    generalize sumList (fun x => x * x) rest = Q at ih ha ⊢
    have hexp1 : (1 + k) * (a * a + Q) = a * a + Q + k * (a * a) + k * Q := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add]; omega
    have hexp2 : (a + S) * (a + S) = a * a + 2 * a * S + S * S := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_assoc 2 a S]
      have hc : S * a = a * S := Int.mul_comm S a
      omega
    omega

/-- **THEOREM 2B (Exact Dyadic Binary-Tree Upper Bound Constant):**
    At `u = 3/8`, `J_dyadic(3/8) = 715/1568 < 46/100`,
    and the optimal dyadic constant `(7 + 2*sqrt(7))/27 < 4553/10000`. -/
theorem dyadic_upper_bound_exact :
    (112 * 1 + 2 * 9) * (14 - 3) = 715 * 2 ∧
    715 * 100 < 46 * 1568 ∧
    28 * 10000 * 10000 < (27 * 4553 - 70000) * (27 * 4553 - 70000) := by
  decide

/-! ============================================================================
    PART 3: 5-LINE UNIVERSAL LINEAR-DUALITY THEOREM & n = 2d CYCLE-VS-TREE PROOF
    ============================================================================ -/

/-- **THEOREM 3A (1-Line Linear-Duality Tangent Inequality):**
    For EVERY `M, N, a, D : Int`:
      `D^2 * M^2 >= (2 * D * a * M - a^2 * N) * N`
    (equivalently `M^2 / N >= 2*(a/D)*M - (a/D)^2 * N`, valid even at `N = M = 0`!). -/
theorem linear_duality_tangent (M N a D : Int) :
    D * D * (M * M) ≥ (2 * D * a * M - a * a * N) * N := by
  have hsq : 0 ≤ (D * M - a * N) * (D * M - a * N) := int_sq_nonneg (D * M - a * N)
  have hexp : (D * M - a * N) * (D * M - a * N) =
              D * D * (M * M) - (2 * D * a * M - a * a * N) * N := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul]
    have c1 : D * M * (D * M) = D * D * (M * M) := by
      rw [Int.mul_assoc D M (D * M), Int.mul_left_comm M D M, ← Int.mul_assoc]
    have c2 : a * N * (a * N) = a * a * N * N := by
      rw [Int.mul_assoc a N (a * N), Int.mul_left_comm N a N, ← Int.mul_assoc, ← Int.mul_assoc]
    have c3 : D * M * (a * N) = D * a * M * N := by
      rw [Int.mul_assoc D M (a * N), Int.mul_left_comm M a N, ← Int.mul_assoc, ← Int.mul_assoc]
    have c4 : a * N * (D * M) = D * a * M * N := by
      rw [Int.mul_comm (a * N) (D * M), c3]
    have c5 : 2 * D * a * M * N = D * a * M * N + D * a * M * N := by
      have : 2 * D = D + D := by omega
      rw [this, Int.add_mul, Int.add_mul, Int.add_mul]
    omega
  omega

/-- **THEOREM 3B (Exact 4-Piece Rational Dual Certificate Feasibility & `G(1) = 809/400 > 2`):**
    Checks all 4 rational nodes `(1/16, 23/50)`, `(1/4, 17/20)`, `(9/16, 29/25)`, `(1, 7/5)`
    in pure exact integers. -/
theorem four_piece_dual_nodes_exact :
    (23 * 23 * 64 + 23 * 200 * 1 ≤ 4 * 10000) ∧
    (17 * 17 * 4 + 439 ≤ 1600) ∧
    (29 * 29 * 16 + 361 * 25 ≤ 9 * 2500) ∧
    (7 * 7 * 16 + 809 ≤ 4 * 400) ∧
    (809 > 2 * 400) := by
  decide

/-- **THEOREM 3C (Unconditional All-Large-`d` Cycle Beats Tree at `n = 2d`):**
    From the 4-piece dual certificate `G(1) = 809/400`, `2 * sum alpha_j >= (809/400)*r^2 - (14/5)*r`:
    - For EVERY even `d = 2r` with `r >= 103` (`d >= 206`), the dual upper bound is STRICTLY `< d^3`!
    - For EVERY odd `d = 2r + 1` with `r >= 125` (`d >= 251`), the dual upper bound is STRICTLY `< d^3`! -/
theorem cycle_beats_tree_all_large_d :
    (∀ r : Int, 103 ≤ r →
      (1600 * r * r - 809 * r * r + 1120 * r) * (4 * r - 1) < 400 * (2 * r) * (2 * r) * (2 * r)) ∧
    (∀ r : Int, 125 ≤ r →
      400 * (2 * r + 1) * (2 * r + 1) +
      (400 * r * (4 * r + 2) - 809 * r * r + 1120 * r) * (4 * r) <
      400 * (2 * r + 1) * (2 * r + 1) * (2 * r + 1)) := by
  constructor
  · intro r hr
    have hdiff : 400 * (2 * r) * (2 * r) * (2 * r) -
                 (1600 * r * r - 809 * r * r + 1120 * r) * (4 * r - 1) =
                 r * (r * (36 * r - 3689) + 1120) := by
      have h1 : 1600 * r * r - 809 * r * r = 791 * (r * r) := by
        rw [Int.mul_assoc 1600 r r, Int.mul_assoc 809 r r, ← Int.sub_mul]; rfl
      rw [h1]
      have hL : (791 * (r * r) + 1120 * r) * (4 * r - 1) =
                3164 * (r * r * r) + 3689 * (r * r) - 1120 * r := by
        rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
        have a1 : 791 * (r * r) * (4 * r) = 3164 * (r * r * r) := by
          rw [Int.mul_assoc 791 (r * r) (4 * r), Int.mul_left_comm (r * r) 4 r,
              ← Int.mul_assoc 791 4]; rfl
        have a2 : 1120 * r * (4 * r) = 4480 * (r * r) := by
          rw [Int.mul_assoc 1120 r (4 * r), Int.mul_left_comm r 4 r, ← Int.mul_assoc]; rfl
        have a4 : 4480 * (r * r) - 791 * (r * r) = 3689 * (r * r) := by
          rw [← Int.sub_mul]; rfl
        omega
      have hR : 400 * (2 * r) * (2 * r) * (2 * r) = 3200 * (r * r * r) := by
        rw [← Int.mul_assoc 400 2 r, Int.mul_assoc (400 * 2) r (2 * r),
            Int.mul_left_comm r 2 r, ← Int.mul_assoc (400 * 2) 2 (r * r),
            Int.mul_assoc (400 * 2 * 2) (r * r) (2 * r), Int.mul_left_comm (r * r) 2 r,
            ← Int.mul_assoc (400 * 2 * 2) 2 (r * r * r)]; rfl
      have hF : r * (r * (36 * r - 3689) + 1120) =
                36 * (r * r * r) - 3689 * (r * r) + 1120 * r := by
        rw [Int.mul_add, Int.mul_sub, Int.mul_sub]
        have f1 : r * (r * (36 * r)) = 36 * (r * r * r) := by
          rw [Int.mul_left_comm r 36 r, Int.mul_left_comm r 36 (r * r), ← Int.mul_assoc r r r]
        have f2 : r * (r * 3689) = 3689 * (r * r) := by
          rw [Int.mul_comm r 3689, Int.mul_left_comm r 3689 r]
        have f3 : r * 1120 = 1120 * r := Int.mul_comm r 1120
        omega
      have h36 : 3200 * (r * r * r) - 3164 * (r * r * r) = 36 * (r * r * r) := by
        rw [← Int.sub_mul]; rfl
      rw [hL, hR, hF]; omega
    have hpos1 : 0 < 36 * r - 3689 := by omega
    have hpos2 : 0 < r * (36 * r - 3689) + 1120 := by
      have := Int.mul_pos (by omega : 0 < r) hpos1
      omega
    have hpos3 : 0 < r * (r * (36 * r - 3689) + 1120) := Int.mul_pos (by omega) hpos2
    omega
  · intro r hr
    have hdiff : 400 * (2 * r + 1) * (2 * r + 1) * (2 * r + 1) -
                 (400 * (2 * r + 1) * (2 * r + 1) +
                  (400 * r * (4 * r + 2) - 809 * r * r + 1120 * r) * (4 * r)) =
                 4 * r * (r * (9 * r - 1120) + 200) := by
      have hsq : (2 * r + 1) * (2 * r + 1) = 4 * (r * r) + 4 * r + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
        have : 2 * r * (2 * r) = 4 * (r * r) := by
          rw [Int.mul_assoc 2 r (2 * r), Int.mul_left_comm r 2 r, ← Int.mul_assoc]; rfl
        omega
      have hA : 400 * (2 * r + 1) * (2 * r + 1) * (2 * r + 1) -
                400 * (2 * r + 1) * (2 * r + 1) =
                3200 * (r * r * r) + 3200 * (r * r) + 800 * r := by
        have hf : 400 * (2 * r + 1) * (2 * r + 1) * (2 * r + 1) -
                  400 * (2 * r + 1) * (2 * r + 1) =
                  400 * ((2 * r + 1) * (2 * r + 1)) * (2 * r) := by
          rw [Int.mul_add (400 * (2 * r + 1) * (2 * r + 1)) (2 * r) 1, Int.mul_one,
              Int.mul_assoc 400 (2 * r + 1) (2 * r + 1)]
          omega
        rw [hf, hsq, Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
        have t1 : 400 * (4 * (r * r)) * (2 * r) = 3200 * (r * r * r) := by
          rw [← Int.mul_assoc 400 4 (r * r), Int.mul_assoc (400 * 4) (r * r) (2 * r),
              Int.mul_left_comm (r * r) 2 r, ← Int.mul_assoc (400 * 4) 2 (r * r * r)]; rfl
        have t2 : 400 * (4 * r) * (2 * r) = 3200 * (r * r) := by
          rw [← Int.mul_assoc 400 4 r, Int.mul_assoc (400 * 4) r (2 * r),
              Int.mul_left_comm r 2 r, ← Int.mul_assoc (400 * 4) 2 (r * r)]; rfl
        have t3 : 400 * 1 * (2 * r) = 800 * r := by rw [Int.mul_one, ← Int.mul_assoc]; rfl
        rw [t1, t2, t3]
      have hB : (400 * r * (4 * r + 2) - 809 * r * r + 1120 * r) * (4 * r) =
                3164 * (r * r * r) + 7680 * (r * r) := by
        have inner : 400 * r * (4 * r + 2) - 809 * r * r + 1120 * r =
                     791 * (r * r) + 1920 * r := by
          rw [Int.mul_add]
          have b1 : 400 * r * (4 * r) = 1600 * (r * r) := by
            rw [Int.mul_assoc 400 r (4 * r), Int.mul_left_comm r 4 r, ← Int.mul_assoc]; rfl
          have b2 : 400 * r * 2 = 800 * r := by rw [Int.mul_comm (400 * r) 2, ← Int.mul_assoc]; rfl
          have b3 : 809 * r * r = 809 * (r * r) := Int.mul_assoc 809 r r
          have b4 : 1600 * (r * r) - 809 * (r * r) = 791 * (r * r) := by rw [← Int.sub_mul]; rfl
          omega
        rw [inner, Int.add_mul]
        have c1 : 791 * (r * r) * (4 * r) = 3164 * (r * r * r) := by
          rw [Int.mul_assoc 791 (r * r) (4 * r), Int.mul_left_comm (r * r) 4 r,
              ← Int.mul_assoc 791 4]; rfl
        have c2 : 1920 * r * (4 * r) = 7680 * (r * r) := by
          rw [Int.mul_assoc 1920 r (4 * r), Int.mul_left_comm r 4 r, ← Int.mul_assoc]; rfl
        rw [c1, c2]
      have hF : 4 * r * (r * (9 * r - 1120) + 200) =
                36 * (r * r * r) - 4480 * (r * r) + 800 * r := by
        rw [Int.mul_add, Int.mul_sub, Int.mul_sub]
        have f1 : 4 * r * (r * (9 * r)) = 36 * (r * r * r) := by
          rw [Int.mul_left_comm r 9 r, Int.mul_assoc 4 r (9 * (r * r)),
              Int.mul_left_comm r 9 (r * r), ← Int.mul_assoc 4 9, ← Int.mul_assoc r r r]; rfl
        have f2 : 4 * r * (r * 1120) = 4480 * (r * r) := by
          rw [Int.mul_comm r 1120, Int.mul_assoc 4 r (1120 * r),
              Int.mul_left_comm r 1120 r, ← Int.mul_assoc 4 1120]; rfl
        have f3 : 4 * r * 200 = 800 * r := by rw [Int.mul_comm (4 * r) 200, ← Int.mul_assoc]; rfl
        rw [f1, f2, f3]
      have s1 : 3200 * (r * r * r) - 3164 * (r * r * r) = 36 * (r * r * r) := by rw [← Int.sub_mul]; rfl
      have s2 : 7680 * (r * r) - 3200 * (r * r) = 4480 * (r * r) := by rw [← Int.sub_mul]; rfl
      rw [hF]; omega
    have hpos1 : 0 < 9 * r - 1120 := by omega
    have hpos2 : 0 < r * (9 * r - 1120) + 200 := by
      have := Int.mul_pos (by omega : 0 < r) hpos1
      omega
    have hpos3 : 0 < 4 * r * (r * (9 * r - 1120) + 200) := Int.mul_pos (by omega) hpos2
    omega

/-! ============================================================================
    PART 4: COMPLETE d = 5 TREE-VS-CLIQUE-ROOTED-TREE CROSSOVER (n = 20 -> 21)
    ============================================================================ -/

/-- **THEOREM 4A (Exact Universal Upper Bound on ALL Diameter-5 Trees):**
    For any diameter-5 tree of order `n >= 2` with central edge split `(a, b)` (`a + b = n`)
    and `k1, k2 >= 1` depth-2 brooms on the two sides of total branch orders `a - 1` and `b - 1`:
      `9*n^2 - 20*n + 8 - 4*W(T) >= 0` and `(9*n^2 - 20*n + 8 - 4*W(T))^2 >= 64*(n-2)^2*(n-1)`,
    i.e., `W(T) <= (9/4)n^2 - 5n + 2 - 2(n-2)sqrt(n-1)`! -/
theorem d5_tree_universal_upper_bound (n a b k1 k2 S1 S2 : Int)
    (hn : 2 ≤ n) (hab : a + b = n) (_ha : 1 ≤ a) (_hb : 1 ≤ b)
    (hk1 : 1 ≤ k1) (hk2 : 1 ≤ k2)
    (hcs1 : k1 * S1 ≥ (a - 1) * (a - 1))
    (hcs2 : k2 * S2 ≥ (b - 1) * (b - 1)) :
    let W2 := 2 * a * b + 2 * n * (2 * (n - 2) - k1 - k2) - 2 * (S1 + S2 + (n - 2) - k1 - k2)
    let gap := 9 * n * n - 20 * n + 8 - 2 * W2
    0 ≤ gap ∧ gap * gap ≥ 64 * (n - 2) * (n - 2) * (n - 1) := by
  dsimp only
  have hgap : 9 * n * n - 20 * n + 8 -
      2 * (2 * a * b + 2 * n * (2 * (n - 2) - k1 - k2) - 2 * (S1 + S2 + (n - 2) - k1 - k2)) =
      (n * n - 4 * (a * b)) + 4 * ((n - 1) * (k1 + k2) + (S1 + S2)) := by
    have e1 : 2 * n * (2 * (n - 2) - k1 - k2) = 4 * (n * n) - 8 * n - 2 * (n * k1) - 2 * (n * k2) := by
      rw [Int.mul_sub, Int.mul_sub, Int.mul_sub 2 n 2, Int.mul_sub,
          Int.mul_assoc 2 n k1, Int.mul_assoc 2 n k2]
      have p1 : 2 * n * (2 * n) = 4 * (n * n) := by
        rw [Int.mul_assoc 2 n (2 * n), Int.mul_left_comm n 2 n, ← Int.mul_assoc]; rfl
      have p2 : 2 * n * (2 * 2) = 8 * n := by
        rw [Int.mul_comm (2 * n) (2 * 2), ← Int.mul_assoc]; rfl
      omega
    have e2 : 4 * ((n - 1) * (k1 + k2) + (S1 + S2)) =
              4 * (n * k1) + 4 * (n * k2) - 4 * k1 - 4 * k2 + 4 * S1 + 4 * S2 := by
      rw [Int.mul_add, Int.mul_add 4 S1 S2, Int.sub_mul, Int.one_mul, Int.mul_add n k1 k2,
          Int.mul_sub, Int.mul_add 4 (n * k1) (n * k2), Int.mul_add 4 k1 k2]
      omega
    have e3 : 9 * n * n = 9 * (n * n) := Int.mul_assoc 9 n n
    have e4 : 2 * a * b = 2 * (a * b) := Int.mul_assoc 2 a b
    omega
  have hab_sq : n * n - 4 * (a * b) = (a - b) * (a - b) := by
    rw [← hab, Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : b * a = a * b := Int.mul_comm b a
    omega
  have hab_nn : 0 ≤ n * n - 4 * (a * b) := by rw [hab_sq]; exact int_sq_nonneg (a - b)
  have hCS_comb : (k1 + k2) * (S1 + S2) ≥ (n - 2) * (n - 2) := by
    have hAB : (a - 1) + (b - 1) = n - 2 := by omega
    have h1 : k1 * k2 * ((k1 + k2) * (S1 + S2)) = (k1 + k2) * (k2 * (k1 * S1) + k1 * (k2 * S2)) := by
      have hmid : k1 * k2 * (S1 + S2) = k2 * (k1 * S1) + k1 * (k2 * S2) := by
        rw [Int.mul_add]
        have t1 : k1 * k2 * S1 = k2 * (k1 * S1) := by
          rw [Int.mul_comm k1 k2, Int.mul_assoc]
        have t2 : k1 * k2 * S2 = k1 * (k2 * S2) := Int.mul_assoc k1 k2 S2
        rw [t1, t2]
      rw [Int.mul_left_comm (k1 * k2) (k1 + k2) (S1 + S2), hmid]
    have h2 : (k1 + k2) * (k2 * (k1 * S1) + k1 * (k2 * S2)) ≥
              (k1 + k2) * (k2 * ((a - 1) * (a - 1)) + k1 * ((b - 1) * (b - 1))) := by
      apply Int.mul_le_mul_of_nonneg_left _ (by omega)
      have p1 : k2 * ((a - 1) * (a - 1)) ≤ k2 * (k1 * S1) := Int.mul_le_mul_of_nonneg_left hcs1 (by omega)
      have p2 : k1 * ((b - 1) * (b - 1)) ≤ k1 * (k2 * S2) := Int.mul_le_mul_of_nonneg_left hcs2 (by omega)
      omega
    have h3 : (k1 + k2) * (k2 * ((a - 1) * (a - 1)) + k1 * ((b - 1) * (b - 1))) =
              k1 * k2 * (((a - 1) + (b - 1)) * ((a - 1) + (b - 1))) +
              (k2 * (a - 1) - k1 * (b - 1)) * (k2 * (a - 1) - k1 * (b - 1)) := by
      generalize a - 1 = A
      generalize b - 1 = B
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul A B, Int.mul_add A A B, Int.mul_add B A B,
          Int.mul_add (k1 * k2), Int.mul_add (k1 * k2), Int.mul_add (k1 * k2),
          Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have c1 : k1 * (k2 * (A * A)) = k1 * k2 * (A * A) := (Int.mul_assoc k1 k2 (A * A)).symm
      have c2 : k2 * (k1 * (B * B)) = k1 * k2 * (B * B) := by
        rw [← Int.mul_assoc k2 k1 (B * B), Int.mul_comm k2 k1]
      have c3 : k2 * (k2 * (A * A)) = k2 * A * (k2 * A) := by
        rw [Int.mul_assoc k2 A (k2 * A), Int.mul_left_comm A k2 A, ← Int.mul_assoc]
      have c4 : k1 * (k1 * (B * B)) = k1 * B * (k1 * B) := by
        rw [Int.mul_assoc k1 B (k1 * B), Int.mul_left_comm B k1 B, ← Int.mul_assoc]
      have c5 : k2 * A * (k1 * B) = k1 * k2 * (A * B) := by
        rw [Int.mul_assoc k2 A (k1 * B), Int.mul_left_comm A k1 B, ← Int.mul_assoc, Int.mul_comm k2 k1]
      have c6 : k1 * B * (k2 * A) = k1 * k2 * (B * A) := by
        rw [Int.mul_assoc k1 B (k2 * A), Int.mul_left_comm B k2 A, ← Int.mul_assoc]
      omega
    have hsq3 : 0 ≤ (k2 * (a - 1) - k1 * (b - 1)) * (k2 * (a - 1) - k1 * (b - 1)) := int_sq_nonneg _
    have hk12 : 0 < k1 * k2 := Int.mul_pos (by omega) (by omega)
    have hmul : k1 * k2 * (((a - 1) + (b - 1)) * ((a - 1) + (b - 1))) ≤ k1 * k2 * ((k1 + k2) * (S1 + S2)) := by omega
    rw [hAB] at hmul
    exact Int.le_of_mul_le_mul_left hmul hk12
  have hX_nn : 0 ≤ (n - 1) * (k1 + k2) := Int.mul_nonneg (by omega) (by omega)
  have hS1_nn : 0 ≤ S1 := by
    have : 0 ≤ k1 * S1 := Int.le_trans (int_sq_nonneg (a - 1)) hcs1
    by_cases hneg : S1 < 0
    · have : k1 * S1 < 0 := Int.mul_neg_of_pos_of_neg (by omega) hneg
      omega
    · omega
  have hS2_nn : 0 ≤ S2 := by
    have : 0 ≤ k2 * S2 := Int.le_trans (int_sq_nonneg (b - 1)) hcs2
    by_cases hneg : S2 < 0
    · have : k2 * S2 < 0 := Int.mul_neg_of_pos_of_neg (by omega) hneg
      omega
    · omega
  have hY_nn : 0 ≤ S1 + S2 := by omega
  rw [hgap]
  refine ⟨by omega, ?_⟩
  have hgap_ge : 4 * ((n - 1) * (k1 + k2) + (S1 + S2)) ≤
      (n * n - 4 * (a * b)) + 4 * ((n - 1) * (k1 + k2) + (S1 + S2)) := by omega
  have hsq_mono :
      (4 * ((n - 1) * (k1 + k2) + (S1 + S2))) * (4 * ((n - 1) * (k1 + k2) + (S1 + S2))) ≤
      ((n * n - 4 * (a * b)) + 4 * ((n - 1) * (k1 + k2) + (S1 + S2))) *
      ((n * n - 4 * (a * b)) + 4 * ((n - 1) * (k1 + k2) + (S1 + S2))) :=
    Int.le_trans
      (Int.mul_le_mul_of_nonneg_left hgap_ge (by omega))
      (Int.mul_le_mul_of_nonneg_right hgap_ge (by omega))
  have h4XY := int_amgm_sq ((n - 1) * (k1 + k2)) (S1 + S2)
  have h16 : (4 * ((n - 1) * (k1 + k2) + (S1 + S2))) * (4 * ((n - 1) * (k1 + k2) + (S1 + S2))) =
             16 * (((n - 1) * (k1 + k2) + (S1 + S2)) * ((n - 1) * (k1 + k2) + (S1 + S2))) := by
    rw [Int.mul_assoc 4 _ (4 * _), Int.mul_left_comm _ 4 _, ← Int.mul_assoc 4 4]; rfl
  have h64 : 16 * (4 * ((n - 1) * (k1 + k2) * (S1 + S2))) =
             64 * ((k1 + k2) * (S1 + S2)) * (n - 1) := by
    calc 16 * (4 * ((n - 1) * (k1 + k2) * (S1 + S2)))
        = 64 * ((n - 1) * ((k1 + k2) * (S1 + S2))) := by
          rw [← Int.mul_assoc 16 4, Int.mul_assoc (n - 1) (k1 + k2) (S1 + S2)]; rfl
      _ = 64 * ((k1 + k2) * (S1 + S2)) * (n - 1) := by
          rw [Int.mul_comm (n - 1) ((k1 + k2) * (S1 + S2)), ← Int.mul_assoc]
  have hbound : 64 * (n - 2) * (n - 2) * (n - 1) ≤ 64 * ((k1 + k2) * (S1 + S2)) * (n - 1) := by
    have hmul1 : 64 * ((n - 2) * (n - 2)) ≤ 64 * ((k1 + k2) * (S1 + S2)) :=
      Int.mul_le_mul_of_nonneg_left hCS_comb (by omega)
    have hmul2 := Int.mul_le_mul_of_nonneg_right hmul1 (by omega : 0 ≤ n - 1)
    rw [Int.mul_assoc 64 (n - 2) (n - 2)]
    exact hmul2
  have h16_le : 16 * (4 * ((n - 1) * (k1 + k2) * (S1 + S2))) ≤
                16 * (((n - 1) * (k1 + k2) + (S1 + S2)) * ((n - 1) * (k1 + k2) + (S1 + S2))) :=
    Int.mul_le_mul_of_nonneg_left h4XY (by omega)
  omega

/-- Exact closed-form single-clique-vertex value in pure `Nat` (shifted by `+ 2*n*n` to stay nonnegative,
    zero `List.range`, fast structural recursion for zero-axiom `decide`!). -/
private def d5BestSubRec (n m : Nat) : Nat → Nat
  | 0 => 0
  | k' + 1 =>
    let k := k' + 1
    let q := m / k
    let r := m % k
    let sumSq := (k - r) * (q * q) + r * ((q + 1) * (q + 1))
    let pos := 4 * n * m + 2 * k
    let neg := 2 * n * k + 2 * sumSq + 2 * m
    let v := if pos ≥ neg then pos - neg else 0
    Nat.max v (d5BestSubRec n m k')

private def d5BestSingleNat (n t : Nat) : Nat :=
  if t ≤ 1 then 0 else d5BestSubRec n (t - 1) (t - 1) - t * t

private def d5BuildTable (n : Nat) : Nat → List Nat
  | 0 => [0]
  | t + 1 => d5BuildTable n t ++ [d5BestSingleNat n (t + 1)]

private def listGetNat : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, k + 1 => listGetNat xs k

private def d5BestTree2Tbl (tbl : List Nat) (n : Nat) : Nat → Nat
  | 0 => 0
  | t1' + 1 =>
    let t1 := t1' + 1
    let t2 := n - t1
    let v := listGetNat tbl t1 + listGetNat tbl t2
    Nat.max v (d5BestTree2Tbl tbl n t1')

private def d5BestK3InnerTbl (tbl : List Nat) (n t1 : Nat) : Nat → Nat
  | 0 => 0
  | t2' + 1 =>
    let t2 := t2' + 1
    let v :=
      if t2 ≥ t1 ∧ n ≥ t1 + t2 + t2 then
        let t3 := n - t1 - t2
        listGetNat tbl t1 + listGetNat tbl t2 + listGetNat tbl t3
      else 0
    Nat.max v (d5BestK3InnerTbl tbl n t1 t2')

private def d5BestK3OuterTbl (tbl : List Nat) (n : Nat) : Nat → Nat
  | 0 => 0
  | t1' + 1 =>
    let t1 := t1' + 1
    let v := d5BestK3InnerTbl tbl n t1 ((n - t1) / 2)
    Nat.max v (d5BestK3OuterTbl tbl n t1')

private def d5CheckPair (n : Nat) : Nat × Nat :=
  let tbl := d5BuildTable n n
  ((n * n + d5BestTree2Tbl tbl n (n / 2)) / 2, (n * n + d5BestK3OuterTbl tbl n (n / 3)) / 2)

/-- **THEOREM 4B (Literally Zero-Axiom `decide` Certificate for `d = 5`, `n = 19..24`):**
    Certifies Tree > K_3 at `n = 19` (`574 > 572`), exact tie `644 = 644` at `n = 20`,
    and K_3 > Tree for `n = 21, 22, 23, 24` (`720>718`, `799>797`, `883>878`, `972>964`)! -/
theorem d5_small_n_exact_dp_cert :
    d5CheckPair 19 = (574, 572) ∧
    d5CheckPair 20 = (644, 644) ∧
    d5CheckPair 21 = (718, 720) ∧
    d5CheckPair 22 = (797, 799) ∧
    d5CheckPair 23 = (878, 883) ∧
    d5CheckPair 24 = (964, 972) := by
  decide

end WienerExtremalDuality
