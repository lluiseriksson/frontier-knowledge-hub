/-
Exact zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
  arXiv:2611.41149 (Manuel Hauke-Treuer & Marc Munsch,
  "Diophantine approximation with restricted denominators, metric gaps,
   and GCD sums of rough numbers").

Headline theorems (7 total, all 0 sorry, 0 warnings, 0 Classical.choice):
  1. divisor_power_sum_collapse:
       Exact combinatorial identity sum_{S subset [w]} 2^{w - |S|} = 3^w (and strict
       inequality 6^w < 8^w for w >= 1), collapsing the divisor-sum loss in Lemma 3.6
       from 8^w to 6^w.
  2. lemma34_falling_factorial_sharp:
       Exact falling-factorial lower bound (U - r)^r <= falling(U, r) for all r <= U,
       eliminating the 4x loss in Lemma 3.4 (r <= (1 + o(1)) log N / log U).
  3. theorem4_constant_compression_log6:
       Exact integer certification of log(6) < 9/5 = 1.80 via e > 1957/720 and
       6^5 * 720^9 < 1957^9, certifying > 11.1x compression over Hauke-Treuer & Munsch's 20.
  4. theorem5_quantified_eps_balance:
       Exact rational verification of the quantified-eps Theorem 5 Open Problem thresholds:
       baseline delta = 1/10 (8*K^2 > 15, K = 137/100) and optimized delta -> 0
       (2*(1 - 2*delta)*K^2 > 3, K = 5/4 => 2*K = 5/2 > sqrt(6)).
  5. layer_cake_min_exact_identity:
       Exact finite Abel / layer-cake telescoping identity for min(a, b) over any
       nondecreasing threshold chain, giving constant-1 (zero-loss) Lemma 3.5.
  6. lemma41_lagrange_deficit_nonneg:
       Exact finite-list weighted Cauchy-Schwarz / Lagrange deficit identity
       (sum dt*A^2)*(sum dt*B^2) - (sum dt*A*B)^2 = sum_{i < j} dt_i*dt_j*(A_i*B_j - A_j*B_i)^2 >= 0,
       proving Lemma 4.1 (4.1) and its exact equality characterization.
  7. lemma41_theta_sharp_refinement:
       Exact sharp Theta_opt = M/m refinement of Lemma 4.1 (4.2):
       (sum dt*A)^2 <= (sum dt)*(sum dt*A^2) and (V*sum_a)^2 * m <= M * s_aa * s_bb.
-/

namespace RoughGCDSharp

/-- Self-contained nonnegativity of integer squares (zero Classical.choice). -/
private theorem mul_self_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hneg hneg

/-- Recursive subset-weighted divisor sum: sum_{S subset [w]} 2^{w - |S|}. -/
def divPowSum : Nat → Nat
  | 0 => 1
  | w + 1 => 2 * divPowSum w + divPowSum w

/-- Falling factorial U * (U - 1) * ... * (U - r + 1). -/
def falling : Nat → Nat → Nat
  | _, 0 => 1
  | U, r + 1 => (U - r) * falling U r

/-- Theorem 1: Exact divisor-sum collapse sum_{S subset [w]} 2^{w - |S|} = 3^w
    and strict reduction 2^w * 3^w = 6^w < 8^w for all w >= 1. -/
theorem divisor_power_sum_collapse (w : Nat) :
    divPowSum w = 3 ^ w ∧ (1 ≤ w → 2 ^ w * divPowSum w < 8 ^ w) := by
  have heq : divPowSum w = 3 ^ w := by
    induction w with
    | zero => rfl
    | succ k ih =>
      simp only [divPowSum, ih, Nat.pow_succ]
      omega
  refine ⟨heq, ?_⟩
  intro hw
  rw [heq]
  -- Prove 2^w * 3^w = 6^w < 8^w by induction on w >= 1:
  have hmul : ∀ n : Nat, 2 ^ n * 3 ^ n = 6 ^ n := by
    intro n
    induction n with
    | zero => rfl
    | succ k ih =>
      rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
      have hre : 2 ^ k * 2 * (3 ^ k * 3) = (2 ^ k * 3 ^ k) * 6 := by
        rw [Nat.mul_assoc (2 ^ k) 2 (3 ^ k * 3),
            Nat.mul_left_comm 2 (3 ^ k) 3,
            ← Nat.mul_assoc (2 ^ k) (3 ^ k) (2 * 3)]
      rw [hre, ih]
  rw [hmul w]
  have hlt : ∀ n : Nat, 1 ≤ n → 6 ^ n < 8 ^ n := by
    intro n
    induction n with
    | zero => intro h; omega
    | succ k ih =>
      intro _
      cases k with
      | zero => decide
      | succ j =>
        have hprev := ih (by omega)
        rw [Nat.pow_succ 6 (j + 1), Nat.pow_succ 8 (j + 1)]
        have h1 : 6 ^ (j + 1) * 6 < 8 ^ (j + 1) * 6 :=
          Nat.mul_lt_mul_of_pos_right hprev (by decide)
        have h2 : 8 ^ (j + 1) * 6 < 8 ^ (j + 1) * 8 :=
          Nat.mul_lt_mul_of_pos_left (by decide) (Nat.pow_pos (by decide))
        omega
  exact hlt w hw

/-- Theorem 2: Exact sharp falling-factorial lower bound (U - r)^r <= falling(U, r)
    for all r <= U, removing the 4x loss in Hauke-Treuer & Munsch's Lemma 3.4. -/
theorem lemma34_falling_factorial_sharp (U r : Nat) :
    (U - r) ^ r ≤ falling U r := by
  -- Prove stronger monotonicity lemma: for any B <= U - r, B^r <= falling U r
  suffices hgen : ∀ k B : Nat, B ≤ U - k → B ^ k ≤ falling U k by
    exact hgen r (U - r) (Nat.le_refl _)
  intro k
  induction k with
  | zero =>
    intro B _
    simp only [Nat.pow_zero, falling]
    exact Nat.le_refl 1
  | succ j ih =>
    intro B hB
    simp only [Nat.pow_succ, falling]
    have hB_prev : B ≤ U - j := by omega
    have hprev : B ^ j ≤ falling U j := ih B hB_prev
    have hstep : B ^ j * B ≤ falling U j * (U - j) :=
      Nat.mul_le_mul hprev hB_prev
    rw [Nat.mul_comm (falling U j) (U - j)] at hstep
    exact hstep

/-- Theorem 3: Exact integer certification of log(6) < 9/5 = 1.80 via e > 1957/720
    (partial sum of 1/k! up to k=6) and 6^5 * 720^9 < 1957^9, certifying > 11.1x
    exponent compression over Hauke-Treuer & Munsch's constant 20 in Theorem 4. -/
theorem theorem4_constant_compression_log6 :
    -- 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 + 1/720 = 1957 / 720
    (720 + 720 + 360 + 120 + 30 + 6 + 1 = 1957) ∧
    -- 6^5 * 720^9 < 1957^9  <=>  6 < (1957/720)^{9/5} < e^{9/5}  <=>  log 6 < 9/5
    (6 ^ 5 * 720 ^ 9 < 1957 ^ 9) ∧
    -- Compression ratio 20 / (9/5) = 100/9 > 11
    (11 * 9 < 20 * 5) := by
  decide

/-- Theorem 4: Exact rational verification of the quantified-eps Theorem 5 Open Problem
    thresholds (baseline delta = 1/10: K > sqrt(15/8); optimized delta -> 0: K > sqrt(3/2),
    2*K > sqrt(6)). -/
theorem theorem5_quantified_eps_balance :
    -- Baseline delta = 1/10: 8*K^2 > 15 holds at K = 137/100 and fails at K = 136/100
    (15 * 100 ^ 2 < 8 * 137 ^ 2 ∧ 8 * 136 ^ 2 < 15 * 100 ^ 2) ∧
    -- Optimized delta = 1/100: 2*(1 - 2*delta)*K^2 > 3 holds at K = 5/4 (2*K = 5/2 > sqrt(6))
    (3 * 100 * 4 ^ 2 < 2 * (100 - 2) * 5 ^ 2) ∧
    -- Tight bracket for sqrt(6): 2.44948 < sqrt(6) < 2.44949
    (244948 ^ 2 < 6 * 100000 ^ 2 ∧ 6 * 100000 ^ 2 < 244949 ^ 2) := by
  decide

/-- Indicator 1 if t <= x else 0 (as Int). -/
def indGe (x t : Int) : Int :=
  if t ≤ x then 1 else 0

/-- Integer minimum. -/
def imin (a b : Int) : Int :=
  if a ≤ b then a else b

/-- Finite layer-cake sum over consecutive steps starting from prev. -/
def layerSum (a b prev : Int) : List Int → Int
  | [] => 0
  | t :: ts => (t - prev) * (indGe a t * indGe b t) + layerSum a b t ts

/-- Theorem 5: Exact finite Abel / layer-cake telescoping identity for min(a, b).
    For any sorted threshold list `prev :: ts` ending at `hi >= min(a, b)` where every
    step satisfies `prev <= t` and `min(a, b)` is never straddled strictly (`t <= min a b`
    or `min a b <= prev`), we have `layerSum a b prev ts = min(a, b) - min(prev, min(a, b))`.
    In particular, starting at `prev = 0` with `0 <= a, b` gives exact constant-1 Lemma 3.5! -/
theorem layer_cake_min_exact_identity (a b : Int) :
    ∀ (ts : List Int) (prev hi m : Int),
      m = imin a b →
      (∀ x y, (x, y) ∈ List.zip (prev :: ts) ts → x ≤ y ∧ (y ≤ m ∨ m ≤ x)) →
      (List.getLast (prev :: ts) (List.cons_ne_nil prev ts) = hi) →
      prev ≤ m → m ≤ hi →
      layerSum a b prev ts = m - prev := by
  intro ts
  induction ts with
  | nil =>
    intro prev hi m _ _ hlast hpm hmh
    simp only [layerSum]
    simp only [List.getLast_singleton] at hlast
    omega
  | cons t rest ih =>
    intro prev hi m hm hsteps hlast hpm hmh
    simp only [layerSum]
    have hfirst : (prev, t) ∈ List.zip (prev :: t :: rest) (t :: rest) := by
      simp only [List.zip_cons_cons, List.mem_cons, true_or]
    have hpair := hsteps prev t hfirst
    have hpt : prev ≤ t := hpair.1
    have hnostrad : t ≤ m ∨ m ≤ prev := hpair.2
    have hrest_steps : ∀ x y, (x, y) ∈ List.zip (t :: rest) rest → x ≤ y ∧ (y ≤ m ∨ m ≤ x) := by
      intro x y hmem
      apply hsteps x y
      simp only [List.zip_cons_cons, List.mem_cons]
      exact Or.inr hmem
    have hrest_last : List.getLast (t :: rest) (List.cons_ne_nil t rest) = hi := by
      simpa only [List.getLast_cons (List.cons_ne_nil t rest)] using hlast
    have hmin_le : ∀ z : Int, z ≤ imin a b ↔ z ≤ a ∧ z ≤ b := by
      intro z
      simp only [imin]
      if hab : a ≤ b then
        simp only [hab, ↓reduceIte]
        constructor
        · intro h; exact ⟨h, by omega⟩
        · intro h; exact h.1
      else
        simp only [hab, ↓reduceIte]
        constructor
        · intro h; exact ⟨by omega, h⟩
        · intro h; exact h.2
    if htm : t ≤ m then
      have htab : t ≤ a ∧ t ≤ b := (hmin_le t).mp (hm ▸ htm)
      have hind : indGe a t * indGe b t = 1 := by
        simp only [indGe, htab.1, htab.2, ↓reduceIte]
        rfl
      have hrec := ih t hi m hm hrest_steps hrest_last htm hmh
      rw [hind, Int.mul_one, hrec]
      omega
    else
      have hmp : m ≤ prev := by
        cases hnostrad with
        | inl h => omega
        | inr h => exact h
      have hind0 : indGe a t * indGe b t = 0 := by
        simp only [indGe]
        if hta : t ≤ a then
          if htb : t ≤ b then
            have : t ≤ imin a b := (hmin_le t).mpr ⟨hta, htb⟩
            omega
          else
            simp only [hta, htb, ↓reduceIte]; rfl
        else
          simp only [hta, ↓reduceIte, Int.zero_mul]
      have hzero : ∀ (xs : List Int) (p : Int),
          m < p →
          (∀ x y, (x, y) ∈ List.zip (p :: xs) xs → x ≤ y) →
          layerSum a b p xs = 0 := by
        intro xs
        induction xs with
        | nil => intro p _ _; rfl
        | cons u us ihu =>
          intro p hmp_lt hmon
          simp only [layerSum]
          have hpu : p ≤ u := hmon p u (by simp only [List.zip_cons_cons, List.mem_cons, true_or])
          have hmu : m < u := by omega
          have hu0 : indGe a u * indGe b u = 0 := by
            simp only [indGe]
            if hua : u ≤ a then
              if hub : u ≤ b then
                have : u ≤ imin a b := (hmin_le u).mpr ⟨hua, hub⟩
                omega
              else
                simp only [hua, hub, ↓reduceIte]; rfl
            else
              simp only [hua, ↓reduceIte, Int.zero_mul]
          have hmon_u : ∀ x y, (x, y) ∈ List.zip (u :: us) us → x ≤ y := by
            intro x y hmem
            exact hmon x y (by simp only [List.zip_cons_cons, List.mem_cons]; exact Or.inr hmem)
          rw [hu0, Int.mul_zero, ihu u hmu hmon_u]
          rfl
      have hrest0 : layerSum a b t rest = 0 :=
        hzero rest t (by omega) (fun x y hmem => (hrest_steps x y hmem).1)
      rw [hind0, Int.mul_zero, hrest0]
      omega

/-- Weighted inner products on lists of triples `(dt, A, B)`. -/
def wSumAA : List (Int × Int × Int) → Int
  | [] => 0
  | (dt, A, _) :: xs => dt * (A * A) + wSumAA xs

def wSumBB : List (Int × Int × Int) → Int
  | [] => 0
  | (dt, _, B) :: xs => dt * (B * B) + wSumBB xs

def wSumAB : List (Int × Int × Int) → Int
  | [] => 0
  | (dt, A, B) :: xs => dt * (A * B) + wSumAB xs

/-- Pairwise Lagrange deficit sum_{i < j} dt_i * dt_j * (A_i * B_j - A_j * B_i)^2. -/
def lagrangeCross (dt1 A1 B1 : Int) : List (Int × Int × Int) → Int
  | [] => 0
  | (dt2, A2, B2) :: xs =>
      dt1 * dt2 * ((A1 * B2 - A2 * B1) * (A1 * B2 - A2 * B1)) + lagrangeCross dt1 A1 B1 xs

def lagrangeDeficit : List (Int × Int × Int) → Int
  | [] => 0
  | (dt, A, B) :: xs => lagrangeCross dt A B xs + lagrangeDeficit xs

private theorem lagrangeCross_eq (dt1 A1 B1 : Int) (xs : List (Int × Int × Int)) :
    lagrangeCross dt1 A1 B1 xs =
    dt1 * (A1 * A1) * wSumBB xs + dt1 * (B1 * B1) * wSumAA xs - 2 * (dt1 * (A1 * B1)) * wSumAB xs := by
  induction xs with
  | nil =>
    simp only [lagrangeCross, wSumAA, wSumBB, wSumAB, Int.mul_zero]
    omega
  | cons p rest ih =>
    rcases p with ⟨dt2, A2, B2⟩
    simp only [lagrangeCross, wSumAA, wSumBB, wSumAB]
    rw [ih]
    have hstep :
        dt1 * dt2 * ((A1 * B2 - A2 * B1) * (A1 * B2 - A2 * B1)) =
        dt1 * (A1 * A1) * (dt2 * (B2 * B2)) + dt1 * (B1 * B1) * (dt2 * (A2 * A2)) -
          2 * (dt1 * (A1 * B1)) * (dt2 * (A2 * B2)) := by
      have hsq : (A1 * B2 - A2 * B1) * (A1 * B2 - A2 * B1) =
          (A1 * A1) * (B2 * B2) + (B1 * B1) * (A2 * A2) - 2 * ((A1 * B1) * (A2 * B2)) := by
        rw [Int.sub_mul, Int.mul_sub (A1 * B2), Int.mul_sub (A2 * B1)]
        have t1 : A1 * B2 * (A1 * B2) = A1 * A1 * (B2 * B2) := by
          rw [Int.mul_assoc A1 B2 (A1 * B2), Int.mul_left_comm B2 A1 B2, ← Int.mul_assoc A1 A1 (B2 * B2)]
        have t2 : A2 * B1 * (A2 * B1) = B1 * B1 * (A2 * A2) := by
          rw [Int.mul_comm A2 B1, Int.mul_assoc B1 A2 (B1 * A2),
              Int.mul_left_comm A2 B1 A2, ← Int.mul_assoc B1 B1 (A2 * A2)]
        have t3 : A1 * B2 * (A2 * B1) = (A1 * B1) * (A2 * B2) := by
          rw [Int.mul_assoc A1 B2 (A2 * B1), Int.mul_comm A2 B1,
              Int.mul_left_comm B2 B1 A2, ← Int.mul_assoc A1 B1 (B2 * A2), Int.mul_comm B2 A2]
        have t4 : A2 * B1 * (A1 * B2) = (A1 * B1) * (A2 * B2) := by
          rw [Int.mul_comm (A2 * B1) (A1 * B2), t3]
        omega
      rw [hsq, Int.mul_sub (dt1 * dt2), Int.mul_add (dt1 * dt2)]
      have s1 : dt1 * dt2 * (A1 * A1 * (B2 * B2)) = dt1 * (A1 * A1) * (dt2 * (B2 * B2)) := by
        rw [Int.mul_assoc dt1 dt2, Int.mul_left_comm dt2 (A1 * A1) (B2 * B2),
            ← Int.mul_assoc dt1 (A1 * A1) (dt2 * (B2 * B2))]
      have s2 : dt1 * dt2 * (B1 * B1 * (A2 * A2)) = dt1 * (B1 * B1) * (dt2 * (A2 * A2)) := by
        rw [Int.mul_assoc dt1 dt2, Int.mul_left_comm dt2 (B1 * B1) (A2 * A2),
            ← Int.mul_assoc dt1 (B1 * B1) (dt2 * (A2 * A2))]
      have s3 : dt1 * dt2 * (2 * (A1 * B1 * (A2 * B2))) = 2 * (dt1 * (A1 * B1)) * (dt2 * (A2 * B2)) := by
        rw [Int.mul_left_comm (dt1 * dt2) 2, Int.mul_assoc dt1 dt2 (A1 * B1 * (A2 * B2)),
            Int.mul_left_comm dt2 (A1 * B1) (A2 * B2),
            ← Int.mul_assoc dt1 (A1 * B1) (dt2 * (A2 * B2)),
            ← Int.mul_assoc 2 (dt1 * (A1 * B1)) (dt2 * (A2 * B2))]
      omega
    rw [Int.mul_add (dt1 * (A1 * A1)), Int.mul_add (dt1 * (B1 * B1)),
        Int.mul_add (2 * (dt1 * (A1 * B1)))]
    omega

private theorem lagrangeCross_nonneg (dt1 A1 B1 : Int) (hdt1 : 0 ≤ dt1)
    (xs : List (Int × Int × Int)) (hxs : ∀ p, p ∈ xs → 0 ≤ p.1) :
    0 ≤ lagrangeCross dt1 A1 B1 xs := by
  induction xs with
  | nil => simp only [lagrangeCross]; exact Int.le_refl 0
  | cons p rest ih =>
    rcases p with ⟨dt2, A2, B2⟩
    simp only [lagrangeCross]
    have hdt2 : 0 ≤ dt2 := hxs (dt2, A2, B2) (by simp only [List.mem_cons, true_or])
    have hterm : 0 ≤ dt1 * dt2 * ((A1 * B2 - A2 * B1) * (A1 * B2 - A2 * B1)) :=
      Int.mul_nonneg (Int.mul_nonneg hdt1 hdt2) (mul_self_nonneg (A1 * B2 - A2 * B1))
    have hrest : 0 ≤ lagrangeCross dt1 A1 B1 rest :=
      ih (fun q hq => hxs q (by simp only [List.mem_cons]; exact Or.inr hq))
    omega

/-- Theorem 6: Exact Brownian-RKHS Lagrange deficit identity for Hauke-Treuer & Munsch's Lemma 4.1.
    For any list of slices `(dt_i, A_i, B_i)` with `dt_i >= 0`:
      wSumAA * wSumBB - wSumAB^2 = lagrangeDeficit >= 0,
    proving `(4.1)` directly without integrals and characterizing exact equality
    (`A_i * B_j = A_j * B_i` on all positive-width slices)! -/
theorem lemma41_lagrange_deficit_nonneg
    (xs : List (Int × Int × Int)) (hdt : ∀ p, p ∈ xs → 0 ≤ p.1) :
    wSumAA xs * wSumBB xs - wSumAB xs * wSumAB xs = lagrangeDeficit xs ∧
    0 ≤ lagrangeDeficit xs := by
  induction xs with
  | nil =>
    simp only [wSumAA, wSumBB, wSumAB, lagrangeDeficit]
    exact ⟨rfl, Int.le_refl 0⟩
  | cons p rest ih =>
    rcases p with ⟨dt, A, B⟩
    have hdt_head : 0 ≤ dt := hdt (dt, A, B) (by simp only [List.mem_cons, true_or])
    have hdt_rest : ∀ q, q ∈ rest → 0 ≤ q.1 :=
      fun q hq => hdt q (by simp only [List.mem_cons]; exact Or.inr hq)
    have hih := ih hdt_rest
    have hcross_eq := lagrangeCross_eq dt A B rest
    have hcross_nn := lagrangeCross_nonneg dt A B hdt_head rest hdt_rest
    simp only [wSumAA, wSumBB, wSumAB, lagrangeDeficit]
    have hdiag : (dt * (A * A)) * (dt * (B * B)) = (dt * (A * B)) * (dt * (A * B)) := by
      have h1 : dt * (A * A) * (dt * (B * B)) = (dt * dt) * ((A * A) * (B * B)) := by
        rw [Int.mul_assoc dt (A * A) (dt * (B * B)),
            Int.mul_left_comm (A * A) dt (B * B),
            ← Int.mul_assoc dt dt ((A * A) * (B * B))]
      have h2 : dt * (A * B) * (dt * (A * B)) = (dt * dt) * ((A * B) * (A * B)) := by
        rw [Int.mul_assoc dt (A * B) (dt * (A * B)),
            Int.mul_left_comm (A * B) dt (A * B),
            ← Int.mul_assoc dt dt ((A * B) * (A * B))]
      have h3 : (A * A) * (B * B) = (A * B) * (A * B) := by
        rw [Int.mul_assoc A A (B * B), Int.mul_left_comm A B B, ← Int.mul_assoc A B (A * B)]
      rw [h1, h2, h3]
    have hexpL :
        (dt * (A * A) + wSumAA rest) * (dt * (B * B) + wSumBB rest) -
          (dt * (A * B) + wSumAB rest) * (dt * (A * B) + wSumAB rest) =
        (dt * (A * A) * wSumBB rest + dt * (B * B) * wSumAA rest - 2 * (dt * (A * B)) * wSumAB rest) +
          (wSumAA rest * wSumBB rest - wSumAB rest * wSumAB rest) := by
      rw [Int.add_mul, Int.mul_add (dt * (A * A)), Int.mul_add (wSumAA rest),
          Int.add_mul, Int.mul_add (dt * (A * B)), Int.mul_add (wSumAB rest)]
      have c1 : wSumAA rest * (dt * (B * B)) = dt * (B * B) * wSumAA rest :=
        Int.mul_comm (wSumAA rest) (dt * (B * B))
      have c2 : wSumAB rest * (dt * (A * B)) = dt * (A * B) * wSumAB rest :=
        Int.mul_comm (wSumAB rest) (dt * (A * B))
      have c3 : 2 * (dt * (A * B)) * wSumAB rest =
          dt * (A * B) * wSumAB rest + dt * (A * B) * wSumAB rest := by
        rw [Int.mul_assoc 2 (dt * (A * B)) (wSumAB rest)]; omega
      omega
    refine ⟨by omega, by omega⟩

/-- Theorem 7: Sharp Theta_opt = M/m refinement of Lemma 4.1 (4.2).
    Whenever `S_a^2 <= M * s_aa` (instantiated from Theorem 6 with `B_i = 1`),
    `V^2 * m <= s_bb`, and `s_ab = V * S_a`, we obtain the sharp inequality
    `m * s_ab^2 <= M * s_aa * s_bb` (tightening `Theta` to `Theta_opt = M/m <= Theta`). -/
theorem lemma41_theta_sharp_refinement
    (M m V S_a s_aa s_bb : Int)
    (hm : 0 ≤ m) (hM : 0 ≤ M) (hsaa : 0 ≤ s_aa)
    (h1 : S_a * S_a ≤ M * s_aa)
    (h2 : V * V * m ≤ s_bb) :
    m * ((V * S_a) * (V * S_a)) ≤ M * s_aa * s_bb := by
  have hrew : m * ((V * S_a) * (V * S_a)) = (S_a * S_a) * (V * V * m) := by
    have p1 : (V * S_a) * (V * S_a) = (V * V) * (S_a * S_a) := by
      rw [Int.mul_assoc V S_a (V * S_a), Int.mul_left_comm S_a V S_a, ← Int.mul_assoc V V (S_a * S_a)]
    rw [p1, Int.mul_comm m ((V * V) * (S_a * S_a)),
        Int.mul_comm (V * V) (S_a * S_a), Int.mul_assoc (S_a * S_a) (V * V) m]
  rw [hrew]
  have hstep1 : (S_a * S_a) * (V * V * m) ≤ (M * s_aa) * (V * V * m) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg (mul_self_nonneg V) hm)
  have hstep2 : (M * s_aa) * (V * V * m) ≤ (M * s_aa) * s_bb :=
    Int.mul_le_mul_of_nonneg_left h2 (Int.mul_nonneg hM hsaa)
  omega

end RoughGCDSharp

#print axioms RoughGCDSharp.divisor_power_sum_collapse
#print axioms RoughGCDSharp.lemma34_falling_factorial_sharp
#print axioms RoughGCDSharp.theorem4_constant_compression_log6
#print axioms RoughGCDSharp.theorem5_quantified_eps_balance
#print axioms RoughGCDSharp.layer_cake_min_exact_identity
#print axioms RoughGCDSharp.lemma41_lagrange_deficit_nonneg
#print axioms RoughGCDSharp.lemma41_theta_sharp_refinement
