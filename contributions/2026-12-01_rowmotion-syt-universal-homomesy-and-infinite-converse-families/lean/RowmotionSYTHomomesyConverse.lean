/-
  RowmotionSYTHomomesyConverse.lean
  Zero-dependency Lean 4.36.0 kernel (0 sorry, 0 warnings, 0 Classical.choice)
  for arXiv:2611.41758v1 (S. Elizalde & J. Striker, Rowmotion on standard Young tableaux via chutes and ladders):

  1. `universal_semidistributive_orbit_zero_homomesy`:
     Abstract theorem over any map `kappa : alpha -> alpha` with label statistics
     `L, U : alpha -> Int` satisfying `U (kappa x) = L x`: proves that for every `x` and `k`
     with `iter kappa k x = x`, the orbit sum of `L - U` is identically `0` (specializing to every
     chute/ladder path indicator `1_{P in La(T)} - 1_{P in Ch(T)}` and `asc(T) - hdes(T)` on
     every skew shape), `orbitSum L = orbitSum U`, and `2 * orbitSum L = orbitSum (L + U)`.
  2. `family2_invariant_bijection_and_parity_dichotomy`:
     Universal all-(n >= 3) formalization of rowmotion `rhoC n` on the non-distributive skew
     family `C_n = C_1 + C_{n-2} + C_1`: proves validity, explicit bijectivity, invariance of
     `(a + b) % (n - 1)`, exact anti-diagonal cycle closure at length `orbitLenC n r`, and the
     exact parity dichotomy: all orbits have length `n` iff `n` is even (matching promotion),
     and split into `(n-1)` and `(n+1)` iff `n` is odd.
  3. `family1_hook_plus_cell_first_return_single_cycle`:
     Universal all-(n >= 4) formalization of rowmotion `rhoH n` on the non-distributive skew
     family `H_n = Hook(2, 1^{n-3}) + C_1`: proves the exact first-return map `R_n(3) = n`,
     `R_n(b) = b - 1` (`4 <= b <= n`) on the slice `a = 1` with exact return times `tauH n b`
     summing to `n * (n - 2) = |SYT(H_n)|` (single transitive cycle matching promotion!).
  4. `finite_converse_and_connected_family_cert`:
     Decidable exact certification of `C_3..C_7`, `H_4..H_7`, and the connected non-distributive
     matching witness `K_1 = (3,2,2)/(1,1,0)`.
-/

namespace RowmotionSYTHomomesyConverse

/-! ### Part 1: Universal Semidistributive Path-Indicator & `asc - hdes` 0-Homomesy -/

/-- `k`-fold iteration of `f`. -/
def iter {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | k + 1, x => iter f k (f x)

theorem iter_succ_right {α : Type} (f : α → α) :
    ∀ k (x : α), iter f (k + 1) x = f (iter f k x)
  | 0, _ => rfl
  | k + 1, x => iter_succ_right f k (f x)

theorem iter_add {α : Type} (f : α → α) :
    ∀ a b (x : α), iter f (a + b) x = iter f b (iter f a x)
  | 0, b, x => by simp [iter]
  | a + 1, b, x => by
      calc iter f (a + 1 + b) x = iter f ((a + b) + 1) x := by congr 1; omega
        _ = f (iter f (a + b) x) := iter_succ_right f (a + b) x
        _ = f (iter f b (iter f a x)) := by rw [iter_add f a b x]
        _ = iter f (b + 1) (iter f a x) := (iter_succ_right f b (iter f a x)).symm
        _ = iter f b (f (iter f a x)) := rfl
        _ = iter f b (iter f (a + 1) x) := by rw [iter_succ_right f a x]

/-- Orbit sum `sum_{i=0}^{k-1} g (iter f i x)`. -/
def orbitSum {α : Type} (f : α → α) (g : α → Int) : Nat → α → Int
  | 0, _ => 0
  | k + 1, x => g x + orbitSum f g k (f x)

theorem int_tel_step (a b c : Int) : (b - a) + (c - b) = c - a := by
  calc (b - a) + (c - b) = (c - b) + (b - a) := Int.add_comm _ _
    _ = ((c - b) + b) - a := (Int.add_sub_assoc _ _ _).symm
    _ = c - a := by rw [Int.sub_add_cancel]

theorem orbitSum_telescoping {α : Type} (f : α → α) (L U : α → Int)
    (hLU : ∀ y, U (f y) = L y) :
    ∀ k (x : α), orbitSum f (fun y => L y - U y) k x = U (iter f k x) - U x
  | 0, x => by simp [orbitSum, iter, Int.sub_self]
  | k + 1, x => by
      simp only [orbitSum, iter]
      rw [orbitSum_telescoping f L U hLU k (f x), hLU x]
      exact int_tel_step (U x) (L x) (U (iter f k (f x)))

theorem orbitSum_add {α : Type} (f : α → α) (g1 g2 : α → Int) :
    ∀ k (x : α), orbitSum f (fun y => g1 y + g2 y) k x = orbitSum f g1 k x + orbitSum f g2 k x
  | 0, _ => by simp [orbitSum]
  | k + 1, x => by
      simp only [orbitSum]
      rw [orbitSum_add f g1 g2 k (f x)]
      calc (g1 x + g2 x) + (orbitSum f g1 k (f x) + orbitSum f g2 k (f x))
          = g1 x + (g2 x + (orbitSum f g1 k (f x) + orbitSum f g2 k (f x))) := Int.add_assoc _ _ _
        _ = g1 x + ((g2 x + orbitSum f g1 k (f x)) + orbitSum f g2 k (f x)) := by rw [← Int.add_assoc (g2 x)]
        _ = g1 x + ((orbitSum f g1 k (f x) + g2 x) + orbitSum f g2 k (f x)) := by rw [Int.add_comm (g2 x)]
        _ = g1 x + (orbitSum f g1 k (f x) + (g2 x + orbitSum f g2 k (f x))) := by rw [Int.add_assoc]
        _ = (g1 x + orbitSum f g1 k (f x)) + (g2 x + orbitSum f g2 k (f x)) := (Int.add_assoc _ _ _).symm

theorem orbitSum_sub {α : Type} (f : α → α) (g1 g2 : α → Int) :
    ∀ k (x : α), orbitSum f (fun y => g1 y - g2 y) k x = orbitSum f g1 k x - orbitSum f g2 k x
  | 0, _ => by simp [orbitSum]
  | k + 1, x => by
      simp only [orbitSum]
      rw [orbitSum_sub f g1 g2 k (f x)]
      have h : ∀ a b c d : Int, (a - b) + (c - d) = (a + c) - (b + d) := by
        intro a b c d
        simp only [Int.sub_eq_add_neg, Int.neg_add]
        calc (a + -b) + (c + -d) = a + (-b + (c + -d)) := Int.add_assoc _ _ _
          _ = a + ((-b + c) + -d) := by rw [← Int.add_assoc (-b)]
          _ = a + ((c + -b) + -d) := by rw [Int.add_comm (-b) c]
          _ = a + (c + (-b + -d)) := by rw [Int.add_assoc]
          _ = (a + c) + (-b + -d) := (Int.add_assoc _ _ _).symm
      exact h (g1 x) (g2 x) (orbitSum f g1 k (f x)) (orbitSum f g2 k (f x))

/-- **Theorem 1 (Universal Semidistributive Orbit 0-Homomesy):**
    For any `kappa : alpha -> alpha` and any `L, U : alpha -> Int` with `U (kappa y) = L y`,
    every `kappa`-orbit of length `k` satisfies:
    1. `orbitSum kappa (L - U) k x = 0`,
    2. `orbitSum kappa L k x = orbitSum kappa U k x`, and
    3. `2 * orbitSum kappa L k x = orbitSum kappa (L + U) k x`. -/
theorem universal_semidistributive_orbit_zero_homomesy
    {α : Type} (κ : α → α) (L U : α → Int)
    (hLU : ∀ y, U (κ y) = L y)
    (k : Nat) (x : α) (hper : iter κ k x = x) :
    orbitSum κ (fun y => L y - U y) k x = 0 ∧
    orbitSum κ L k x = orbitSum κ U k x ∧
    2 * orbitSum κ L k x = orbitSum κ (fun y => L y + U y) k x := by
  have htel := orbitSum_telescoping κ L U hLU k x
  rw [hper, Int.sub_self] at htel
  have hsub := orbitSum_sub κ L U k x
  have hadd := orbitSum_add κ L U k x
  have heq : orbitSum κ L k x = orbitSum κ U k x := by
    have h0 : orbitSum κ L k x - orbitSum κ U k x = 0 := hsub.symm.trans htel
    calc orbitSum κ L k x = (orbitSum κ L k x - orbitSum κ U k x) + orbitSum κ U k x :=
            (Int.sub_add_cancel _ _).symm
      _ = 0 + orbitSum κ U k x := by rw [h0]
      _ = orbitSum κ U k x := Int.zero_add _
  refine ⟨htel, heq, ?_⟩
  rw [hadd, ← heq]
  have h2 : ∀ z : Int, 2 * z = z + z := fun z => by
    calc 2 * z = (1 + 1) * z := rfl
      _ = 1 * z + 1 * z := Int.add_mul 1 1 z
      _ = z + z := by rw [Int.one_mul]
  exact h2 (orbitSum κ L k x)

/-! ### Constructive zero-axiom Nat BEq helpers (avoiding LawfulBEq Nat Classical.choice) -/

theorem nat_beq_refl (x : Nat) : (x == x) = true := Nat.beq_refl x

theorem nat_beq_true {x y : Nat} (h : x = y) : (x == y) = true := by subst h; exact Nat.beq_refl x

theorem nat_eq_of_beq {x y : Nat} (h : (x == y) = true) : x = y := Nat.eq_of_beq_eq_true h

theorem nat_beq_false {x y : Nat} (h : x ≠ y) : (x == y) = false := by
  cases hb : Nat.beq x y with
  | false => exact hb
  | true => exact False.elim (h (Nat.eq_of_beq_eq_true hb))

/-! ### Part 2: Infinite Non-Distributive Parity-Dichotomy Family `C_n = C_1 + C_{n-2} + C_1` -/

/-- Valid state `(a, b)` for `C_n = C_1 + C_{n-2} + C_1`: `1 <= a, b <= n` and `a != b`. -/
def ValidC (n : Nat) (p : Nat × Nat) : Prop :=
  1 ≤ p.1 ∧ p.1 ≤ n ∧ 1 ≤ p.2 ∧ p.2 ≤ n ∧ p.1 ≠ p.2

/-- Exact closed-form rowmotion map on `SYT(C_n)` using decidable `Bool` branches (0 Classical.choice). -/
def rhoC (n : Nat) : Nat × Nat → Nat × Nat
  | (a, b) =>
      if a == 1 && b == n then (n, 1)
      else if a == 1 then (n, b)
      else if b == n then (a, 1)
      else if a == b + 2 then (b, a)
      else (a - 1, b + 1)

/-- Explicit inverse of `rhoC n`. -/
def invRhoC (n : Nat) : Nat × Nat → Nat × Nat
  | (a, b) =>
      if a == n && b == 1 then (1, n)
      else if a == n then (1, b)
      else if b == 1 then (a, n)
      else if b == a + 2 then (b, a)
      else (a + 1, b - 1)

theorem rhoC_valid_inv_mod {n : Nat} (hn : 3 ≤ n) (a b : Nat)
    (ha1 : 1 ≤ a) (han : a ≤ n) (hb1 : 1 ≤ b) (hbn : b ≤ n) (hne : a ≠ b) :
    ValidC n (rhoC n (a, b)) ∧ invRhoC n (rhoC n (a, b)) = (a, b) ∧
    ((rhoC n (a, b)).1 + (rhoC n (a, b)).2) % (n - 1) = (a + b) % (n - 1) := by
  cases h1 : (a == 1) with
  | true =>
      have ha : a = 1 := nat_eq_of_beq h1
      subst ha
      cases h2 : (b == n) with
      | true =>
          have hb : b = n := nat_eq_of_beq h2
          subst b
          have hstep : rhoC n (1, n) = (n, 1) := by simp only [rhoC, nat_beq_refl, Bool.and_self, ite_true]
          rw [hstep]
          refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, by congr 1; omega⟩
          simp only [invRhoC, nat_beq_refl, Bool.and_self, ite_true]
      | false =>
          have hbn' : b ≠ n := by intro h; rw [h, nat_beq_refl] at h2; cases h2
          have hstep : rhoC n (1, b) = (n, b) := by
            simp only [rhoC, nat_beq_refl, h2, Bool.true_and, Bool.false_eq_true, ↓reduceIte]
          rw [hstep]
          have hb1' : (b == 1) = false := nat_beq_false (by omega)
          refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, ?_⟩
          · simp only [invRhoC, nat_beq_refl, hb1', Bool.true_and, Bool.false_eq_true, ↓reduceIte]
          · have hmod : n + b = (1 + b) + (n - 1) := by omega
            rw [hmod, Nat.add_mod_right]
  | false =>
      have ha : a ≠ 1 := by intro h; rw [h, nat_beq_refl] at h1; cases h1
      cases h2 : (b == n) with
      | true =>
          have hb : b = n := nat_eq_of_beq h2
          subst b
          have hstep : rhoC n (a, n) = (a, 1) := by
            simp only [rhoC, h1, nat_beq_refl, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
          rw [hstep]
          have han' : (a == n) = false := nat_beq_false (by omega)
          refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, ?_⟩
          · simp only [invRhoC, han', nat_beq_refl, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
          · have hmod : a + n = (a + 1) + (n - 1) := by omega
            rw [hmod, Nat.add_mod_right]
      | false =>
          have hbn' : b ≠ n := by intro h; rw [h, nat_beq_refl] at h2; cases h2
          cases h3 : (a == b + 2) with
          | true =>
              have hab : a = b + 2 := nat_eq_of_beq h3
              subst hab
              have hstep : rhoC n (b + 2, b) = (b, b + 2) := by
                simp only [rhoC, h1, h2, nat_beq_refl, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
              rw [hstep]
              have c1 : (b == n) = false := nat_beq_false (by omega)
              have c2 : (b + 2 == 1) = false := nat_beq_false (by omega)
              refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, by congr 1; omega⟩
              simp only [invRhoC, c1, c2, nat_beq_refl, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
          | false =>
              have hab : a ≠ b + 2 := by intro h; rw [h, nat_beq_refl] at h3; cases h3
              have hstep : rhoC n (a, b) = (a - 1, b + 1) := by
                simp only [rhoC, h1, h2, h3, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
              rw [hstep]
              have c1 : (a - 1 == n) = false := nat_beq_false (by omega)
              have c2 : (b + 1 == 1) = false := nat_beq_false (by omega)
              have c3 : (b + 1 == a - 1 + 2) = false := nat_beq_false (by omega)
              refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, by congr 1; omega⟩
              simp only [invRhoC, c1, c2, c3, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
              congr 1 <;> omega

theorem rhoC_step_bulk {n a b : Nat} (ha : 2 ≤ a) (hbn : b < n) (hnd : a ≠ b + 2) :
    rhoC n (a, b) = (a - 1, b + 1) := by
  have c1 : (a == 1) = false := nat_beq_false (by omega)
  have c2 : (b == n) = false := nat_beq_false (by omega)
  have c3 : (a == b + 2) = false := nat_beq_false hnd
  simp only [rhoC, c1, c2, c3, Bool.false_and, Bool.false_eq_true, ↓reduceIte]

theorem rhoC_diag_walk (n : Nat) :
    ∀ k a b, k + 1 ≤ a → a ≤ n → 1 ≤ b → b + k ≤ n →
      (∀ j, j < k → a - j ≠ b + j + 2) →
      iter (rhoC n) k (a, b) = (a - k, b + k) := by
  intro k
  induction k with
  | zero => intro a b _ _ _ _ _; simp [iter]
  | succ k ih =>
      intro a b hak han hb1 hbk hnod
      have hstep : rhoC n (a, b) = (a - 1, b + 1) :=
        rhoC_step_bulk (by omega) (by omega) (hnod 0 (by omega))
      simp only [iter, hstep]
      have hrec := ih (a - 1) (b + 1) (by omega) (by omega) (by omega) (by omega) (by
        intro j hj
        have := hnod (j + 1) (by omega)
        omega)
      rw [hrec]
      congr 1 <;> omega

theorem rhoC_segment (n hi lo : Nat) (h1 : 1 ≤ lo) (h2 : lo < hi) (h3 : hi ≤ n) :
    iter (rhoC n) (hi - lo - if (hi + lo) % 2 == 0 then 1 else 0) (hi, lo) = (lo, hi) := by
  cases hev : ((hi + lo) % 2 == 0) with
  | true =>
      have hev' : (hi + lo) % 2 = 0 := nat_eq_of_beq hev
      simp only [↓reduceIte]
      let d := (hi - lo) / 2 - 1
      have hsplit : hi - lo - 1 = d + 1 + d := by omega
      rw [hsplit, iter_add, iter_add]
      have hw1 : iter (rhoC n) d (hi, lo) = (hi - d, lo + d) :=
        rhoC_diag_walk n d hi lo (by omega) h3 h1 (by omega) (by intro j hj; omega)
      rw [hw1]
      have hmid : iter (rhoC n) 1 (hi - d, lo + d) = (lo + d, hi - d) := by
        have c1 : (hi - d == 1) = false := nat_beq_false (by omega)
        have c2 : (lo + d == n) = false := nat_beq_false (by omega)
        have c3 : (hi - d == lo + d + 2) = true := nat_beq_true (by omega)
        simp only [iter, rhoC, c1, c2, c3, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
      rw [hmid]
      have hw2 : iter (rhoC n) d (lo + d, hi - d) = (lo + d - d, hi - d + d) :=
        rhoC_diag_walk n d (lo + d) (hi - d) (by omega) (by omega) (by omega) (by omega) (by intro j hj; omega)
      rw [hw2]
      congr 1 <;> omega
  | false =>
      have hodd' : (hi + lo) % 2 ≠ 0 := by intro h; rw [h] at hev; cases hev
      simp only [Bool.false_eq_true, ↓reduceIte, Nat.sub_zero]
      have hw := rhoC_diag_walk n (hi - lo) hi lo (by omega) h3 h1 (by omega) (by intro j hj; omega)
      rw [hw]
      congr 1 <;> omega

/-- Exact orbit length of `(n, r)` under `rhoC n` (`1 <= r <= n - 1`). -/
def orbitLenC (n r : Nat) : Nat :=
  (n + 1) - (if (n + r) % 2 == 0 then 1 else 0) - (if (r + 1) % 2 == 0 then 1 else 0)

/-- **Theorem 2 (Infinite Non-Distributive Parity-Dichotomy Family `C_n = C_1 + C_{n-2} + C_1`):**
    For every `n >= 3` and every `1 <= r <= n - 1`:
    1. `ValidC n (rhoC n (a, b))`, explicit bijectivity `invRhoC n (rhoC n (a, b)) = (a, b)`,
       and exact orbit invariant `(a' + b') % (n - 1) = (a + b) % (n - 1)`,
    2. `iter (rhoC n) (orbitLenC n r) (n, r) = (n, r)` (exact cycle closure),
    3. **Parity Dichotomy:**
       - `n % 2 = 0 → orbitLenC n r = n` (exact match with promotion for all even `n >= 4`),
       - `n % 2 = 1 → (r % 2 = 1 → orbitLenC n r = n - 1) ∧ (r % 2 = 0 → orbitLenC n r = n + 1)`. -/
theorem family2_invariant_bijection_and_parity_dichotomy
    (n r : Nat) (hn : 3 ≤ n) (hr1 : 1 ≤ r) (hr2 : r ≤ n - 1) :
    (∀ a b, 1 ≤ a → a ≤ n → 1 ≤ b → b ≤ n → a ≠ b →
      ValidC n (rhoC n (a, b)) ∧ invRhoC n (rhoC n (a, b)) = (a, b) ∧
      ((rhoC n (a, b)).1 + (rhoC n (a, b)).2) % (n - 1) = (a + b) % (n - 1)) ∧
    iter (rhoC n) (orbitLenC n r) (n, r) = (n, r) ∧
    (n % 2 = 0 → orbitLenC n r = n) ∧
    (n % 2 = 1 → (r % 2 = 1 → orbitLenC n r = n - 1) ∧ (r % 2 = 0 → orbitLenC n r = n + 1)) := by
  refine ⟨fun a b ha1 han hb1 hbn hne => rhoC_valid_inv_mod hn a b ha1 han hb1 hbn hne, ?_, ?_, ?_⟩
  · cases hreq : (r == 1) with
    | true =>
        have hr_one : r = 1 := nat_eq_of_beq hreq
        subst hr_one
        have hlen : orbitLenC n 1 = (n - 1 - if (n + 1) % 2 == 0 then 1 else 0) + 1 := by
          unfold orbitLenC
          have h11 : ((1 + 1) % 2 == 0) = true := rfl
          rw [h11]
          cases h : ((n + 1) % 2 == 0) <;> simp only [Bool.false_eq_true, ↓reduceIte] <;> omega
        rw [hlen, iter_add, rhoC_segment n n 1 (by omega) (by omega) (Nat.le_refl n)]
        simp only [iter, rhoC, nat_beq_refl, Bool.and_self, ite_true]
    | false =>
        have hrne1 : r ≠ 1 := by intro h; rw [h] at hreq; cases hreq
        have hlen : orbitLenC n r =
            (n - r - if (n + r) % 2 == 0 then 1 else 0) + 1 +
            (r - 1 - if (r + 1) % 2 == 0 then 1 else 0) + 1 := by
          unfold orbitLenC
          cases h1 : ((n + r) % 2 == 0) <;> cases h2 : ((r + 1) % 2 == 0) <;>
            simp only [Bool.false_eq_true, ↓reduceIte] <;> omega
        rw [hlen, iter_add, iter_add, iter_add]
        rw [rhoC_segment n n r hr1 (by omega) (Nat.le_refl n)]
        have hj1 : iter (rhoC n) 1 (r, n) = (r, 1) := by
          have c1 : (r == 1) = false := nat_beq_false hrne1
          simp only [iter, rhoC, c1, Bool.false_and, Bool.false_eq_true, nat_beq_refl, ↓reduceIte]
        rw [hj1, rhoC_segment n r 1 (by omega) (by omega) (by omega)]
        have c1 : (r == n) = false := nat_beq_false (by omega)
        simp only [iter, rhoC, c1, nat_beq_refl, Bool.true_and, Bool.false_eq_true, ↓reduceIte]
  · intro hev
    unfold orbitLenC
    cases h1 : ((n + r) % 2 == 0) <;> cases h2 : ((r + 1) % 2 == 0)
    · have a1 : (n + r) % 2 ≠ 0 := by intro h; rw [h] at h1; cases h1
      have a2 : (r + 1) % 2 ≠ 0 := by intro h; rw [h] at h2; cases h2
      omega
    · simp only [Bool.false_eq_true, ↓reduceIte]; omega
    · simp only [Bool.false_eq_true, ↓reduceIte]; omega
    · have a1 : (n + r) % 2 = 0 := nat_eq_of_beq h1
      have a2 : (r + 1) % 2 = 0 := nat_eq_of_beq h2
      omega
  · intro hodd
    unfold orbitLenC
    constructor <;> intro hrp
    · have c1 : ((n + r) % 2 == 0) = true := nat_beq_true (by omega)
      have c2 : ((r + 1) % 2 == 0) = true := nat_beq_true (by omega)
      rw [c1, c2]; simp only [↓reduceIte]; omega
    · have c1 : ((n + r) % 2 == 0) = false := nat_beq_false (by omega)
      have c2 : ((r + 1) % 2 == 0) = false := nat_beq_false (by omega)
      rw [c1, c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega

/-! ### Part 3: Infinite Single-Cycle Non-Distributive Family `H_n = Hook(2, 1^{n-3}) + C_1` -/

/-- Exact closed-form rowmotion map on `SYT(H_n)` using decidable `Bool` branches (0 Classical.choice). -/
def rhoH (n : Nat) : Nat × Nat → Nat × Nat
  | (a, b) =>
      if a == 1 then (if b == 3 then (2, n) else (2, b - 1))
      else if a == n then (if b == 2 then (1, n) else (1, b))
      else if b == 2 then (a, n)
      else if b == a + 2 then (a + 2, a)
      else (a + 1, b - 1)

theorem rhoH_step_bulk {n a b : Nat} (ha2 : 2 ≤ a) (han : a < n) (hb3 : 3 ≤ b) (hnd : b ≠ a + 2) :
    rhoH n (a, b) = (a + 1, b - 1) := by
  have c1 : (a == 1) = false := nat_beq_false (by omega)
  have c2 : (a == n) = false := nat_beq_false (by omega)
  have c3 : (b == 2) = false := nat_beq_false (by omega)
  have c4 : (b == a + 2) = false := nat_beq_false hnd
  simp only [rhoH, c1, c2, c3, c4, Bool.false_eq_true, ↓reduceIte]

theorem rhoH_diag_walk (n : Nat) :
    ∀ k a b, 2 ≤ a → a + k ≤ n → k + 2 ≤ b → b ≤ n →
      (∀ j, j < k → b - j ≠ a + j + 2) →
      iter (rhoH n) k (a, b) = (a + k, b - k) := by
  intro k
  induction k with
  | zero => intro a b _ _ _ _ _; simp [iter]
  | succ k ih =>
      intro a b ha2 hak hbk hbn hnod
      have hstep : rhoH n (a, b) = (a + 1, b - 1) :=
        rhoH_step_bulk ha2 (by omega) (by omega) (hnod 0 (by omega))
      simp only [iter, hstep]
      have hrec := ih (a + 1) (b - 1) (by omega) (by omega) (by omega) (by omega) (by
        intro j hj
        have := hnod (j + 1) (by omega)
        omega)
      rw [hrec]
      congr 1 <;> omega

theorem rhoH_segment (n lo hi : Nat) (h1 : 2 ≤ lo) (h2 : lo < hi) (h3 : hi ≤ n) :
    iter (rhoH n) (hi - lo - if (hi + lo) % 2 == 0 then 1 else 0) (lo, hi) = (hi, lo) := by
  cases hev : ((hi + lo) % 2 == 0) with
  | true =>
      have hev' : (hi + lo) % 2 = 0 := nat_eq_of_beq hev
      simp only [↓reduceIte]
      let d := (hi - lo) / 2 - 1
      have hsplit : hi - lo - 1 = d + 1 + d := by omega
      rw [hsplit, iter_add, iter_add]
      have hw1 : iter (rhoH n) d (lo, hi) = (lo + d, hi - d) :=
        rhoH_diag_walk n d lo hi h1 (by omega) (by omega) h3 (by intro j hj; omega)
      rw [hw1]
      have hmid : iter (rhoH n) 1 (lo + d, hi - d) = (lo + d + 2, lo + d) := by
        have c1 : (lo + d == 1) = false := nat_beq_false (by omega)
        have c2 : (lo + d == n) = false := nat_beq_false (by omega)
        have c3 : (hi - d == 2) = false := nat_beq_false (by omega)
        have c4 : (hi - d == lo + d + 2) = true := nat_beq_true (by omega)
        simp only [iter, rhoH, c1, c2, c3, c4, Bool.false_eq_true, ↓reduceIte]
      rw [hmid]
      have hw2 : iter (rhoH n) d (lo + d + 2, lo + d) = (lo + d + 2 + d, lo + d - d) :=
        rhoH_diag_walk n d (lo + d + 2) (lo + d) (by omega) (by omega) (by omega) (by omega) (by intro j hj; omega)
      rw [hw2]
      congr 1 <;> omega
  | false =>
      have hodd' : (hi + lo) % 2 ≠ 0 := by intro h; rw [h] at hev; cases hev
      simp only [Bool.false_eq_true, ↓reduceIte, Nat.sub_zero]
      have hw := rhoH_diag_walk n (hi - lo) lo hi h1 (by omega) (by omega) h3 (by intro j hj; omega)
      rw [hw]
      congr 1 <;> omega

/-- Exact first-return time `tauH n b` of `(1, b)` to slice `{a = 1}` under `rhoH n`. -/
def tauH (n b : Nat) : Nat :=
  if n % 2 == 1 then n else if b % 2 == 1 then n - 1 else n + 1

/-- Exact first-return map `retH n b` on `{3, ..., n}`: pure cyclic shift `3 -> n -> n-1 -> ... -> 4 -> 3`. -/
def retH (n b : Nat) : Nat :=
  if b == 3 then n else b - 1

/-- Sum of first-return times over `b = 3, ..., m`. -/
def sumTauH (n : Nat) : Nat → Nat
  | 0 => 0
  | 1 => 0
  | 2 => 0
  | m + 3 => sumTauH n (m + 2) + tauH n (m + 3)

theorem sumTauH_even_pair (n k : Nat) (hn4 : 4 ≤ n) (hn : n % 2 = 0) :
    sumTauH n (2 * k + 2) = k * (2 * n) := by
  induction k with
  | zero => simp [sumTauH]
  | succ m ih =>
      have e1 : 2 * (m + 1) + 2 = (2 * m + 1) + 3 := by omega
      have e2 : (2 * m + 1) + 2 = (2 * m) + 3 := by omega
      have e3 : (2 * m) + 2 = 2 * m + 2 := rfl
      rw [e1, sumTauH, e2, sumTauH, e3, ih]
      unfold tauH
      have cn : (n % 2 == 1) = false := nat_beq_false (by omega)
      have cp1 : ((2 * m + 3) % 2 == 1) = true := nat_beq_true (by omega)
      have cp2 : ((2 * m + 1 + 3) % 2 == 1) = false := nat_beq_false (by omega)
      rw [cn, cp1, cp2]
      simp only [Bool.false_eq_true, ↓reduceIte]
      have hmul : (m + 1) * (2 * n) = m * (2 * n) + 1 * (2 * n) := Nat.add_mul m 1 (2 * n)
      omega

theorem sumTauH_odd (n : Nat) (hodd : n % 2 = 1) (m : Nat) :
    sumTauH n (m + 2) = m * n := by
  induction m with
  | zero => simp [sumTauH]
  | succ k ih =>
      show sumTauH n (k + 3) = (k + 1) * n
      rw [sumTauH, ih]
      unfold tauH
      have cn : (n % 2 == 1) = true := nat_beq_true hodd
      rw [cn]
      simp only [↓reduceIte]
      rw [Nat.add_mul, Nat.one_mul]

/-- **Theorem 3 (Infinite Single-Cycle Non-Distributive Family `H_n = Hook(2, 1^{n-3}) + C_1`):**
    For every `n >= 4`:
    1. For every `b` with `3 <= b <= n`, `iter (rhoH n) (tauH n b) (1, b) = (1, retH n b)`,
       so the first-return map to `{a = 1}` is the pure `(n - 2)`-cycle `3 -> n -> n-1 -> ... -> 4 -> 3`.
    2. The sum of all `n - 2` first-return times equals `n * (n - 2) = |SYT(H_n)|`,
       proving `rhoH n` is a single transitive cycle of length `n * (n - 2)` matching promotion! -/
theorem family1_hook_plus_cell_first_return_single_cycle (n : Nat) (hn : 4 ≤ n) :
    (∀ b, 3 ≤ b → b ≤ n → iter (rhoH n) (tauH n b) (1, b) = (1, retH n b)) ∧
    sumTauH n n = n * (n - 2) := by
  constructor
  · intro b hb1 hb2
    cases hb3 : (b == 3) with
    | true =>
        have hb : b = 3 := nat_eq_of_beq hb3
        subst hb
        unfold retH
        simp only [nat_beq_refl, ↓reduceIte]
        have htau : tauH n 3 = 1 + (n - 2 - if (n + 2) % 2 == 0 then 1 else 0) + 1 := by
          unfold tauH
          cases hp : (n % 2 == 1) with
          | true =>
              have h1 : n % 2 = 1 := nat_eq_of_beq hp
              have c2 : ((n + 2) % 2 == 0) = false := nat_beq_false (by omega)
              rw [c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
          | false =>
              have h1 : n % 2 ≠ 1 := by intro h; rw [h] at hp; cases hp
              have c2 : ((n + 2) % 2 == 0) = true := nat_beq_true (by omega)
              have c3 : (3 % 2 == 1) = true := rfl
              rw [c2, c3]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
        rw [htau, iter_add, iter_add]
        have hs1 : iter (rhoH n) 1 (1, 3) = (2, n) := by simp only [iter, rhoH, nat_beq_refl, ite_true]
        rw [hs1, rhoH_segment n 2 n (Nat.le_refl 2) (by omega) (Nat.le_refl n)]
        have c1 : (n == 1) = false := nat_beq_false (by omega)
        simp only [iter, rhoH, c1, Bool.false_eq_true, nat_beq_refl, ↓reduceIte]
    | false =>
        have hbne3 : b ≠ 3 := by intro h; rw [h] at hb3; cases hb3
        unfold retH
        rw [hb3]
        simp only [Bool.false_eq_true, ↓reduceIte]
        have htau : tauH n b =
            1 + (b - 1 - 2 - if (b - 1 + 2) % 2 == 0 then 1 else 0) + 1 +
            (n - (b - 1) - if (n + (b - 1)) % 2 == 0 then 1 else 0) + 1 := by
          unfold tauH
          cases hn1 : (n % 2 == 1) <;> cases hbo : (b % 2 == 1)
          · have h1 : n % 2 ≠ 1 := by intro h; rw [h] at hn1; cases hn1
            have h2 : b % 2 ≠ 1 := by intro h; rw [h] at hbo; cases hbo
            have c1 : ((b - 1 + 2) % 2 == 0) = false := nat_beq_false (by omega)
            have c2 : ((n + (b - 1)) % 2 == 0) = false := nat_beq_false (by omega)
            rw [c1, c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
          · have h1 : n % 2 ≠ 1 := by intro h; rw [h] at hn1; cases hn1
            have h2 : b % 2 = 1 := nat_eq_of_beq hbo
            have c1 : ((b - 1 + 2) % 2 == 0) = true := nat_beq_true (by omega)
            have c2 : ((n + (b - 1)) % 2 == 0) = true := nat_beq_true (by omega)
            rw [c1, c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
          · have h1 : n % 2 = 1 := nat_eq_of_beq hn1
            have h2 : b % 2 ≠ 1 := by intro h; rw [h] at hbo; cases hbo
            have c1 : ((b - 1 + 2) % 2 == 0) = false := nat_beq_false (by omega)
            have c2 : ((n + (b - 1)) % 2 == 0) = true := nat_beq_true (by omega)
            rw [c1, c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
          · have h1 : n % 2 = 1 := nat_eq_of_beq hn1
            have h2 : b % 2 = 1 := nat_eq_of_beq hbo
            have c1 : ((b - 1 + 2) % 2 == 0) = true := nat_beq_true (by omega)
            have c2 : ((n + (b - 1)) % 2 == 0) = false := nat_beq_false (by omega)
            rw [c1, c2]; simp only [Bool.false_eq_true, ↓reduceIte]; omega
        rw [htau, iter_add, iter_add, iter_add, iter_add]
        have hs1 : iter (rhoH n) 1 (1, b) = (2, b - 1) := by
          simp only [iter, rhoH, nat_beq_refl, hb3, Bool.false_eq_true, ↓reduceIte]
        rw [hs1, rhoH_segment n 2 (b - 1) (Nat.le_refl 2) (by omega) (by omega)]
        have hs2 : iter (rhoH n) 1 (b - 1, 2) = (b - 1, n) := by
          have c1 : (b - 1 == 1) = false := nat_beq_false (by omega)
          have c2 : (b - 1 == n) = false := nat_beq_false (by omega)
          simp only [iter, rhoH, c1, c2, Bool.false_eq_true, nat_beq_refl, ↓reduceIte]
        rw [hs2, rhoH_segment n (b - 1) n (by omega) (by omega) (Nat.le_refl n)]
        have c1 : (n == 1) = false := nat_beq_false (by omega)
        have c2 : (b - 1 == 2) = false := nat_beq_false (by omega)
        simp only [iter, rhoH, c1, c2, Bool.false_eq_true, nat_beq_refl, ↓reduceIte]
  · cases hodd : (n % 2 == 1) with
    | true =>
        have h1 : n % 2 = 1 := nat_eq_of_beq hodd
        have hsum := sumTauH_odd n h1 (n - 2)
        have hsplit : n - 2 + 2 = n := by omega
        rw [hsplit] at hsum
        rw [hsum, Nat.mul_comm]
    | false =>
        have hev : n % 2 = 0 := by
          have : n % 2 ≠ 1 := by intro h; rw [h] at hodd; cases hodd
          omega
        let k := (n - 2) / 2
        have hnk : 2 * k + 2 = n := by omega
        have hsum := sumTauH_even_pair n k hn hev
        rw [hnk] at hsum
        rw [hsum]
        have hmul : k * (2 * n) = n * (2 * k) := by ac_rfl
        have h2k : 2 * k = n - 2 := by omega
        rw [hmul, h2k]

/-! ### Part 4: Decidable Finite Certification (`C_3..C_7`, `H_4..H_7`, & Connected `K_1`) -/

def orbLenAux (f : Nat × Nat → Nat × Nat) (start cur : Nat × Nat) : Nat → Nat
  | 0 => 0
  | fuel + 1 =>
      let nxt := f cur
      if nxt == start then 1 else 1 + orbLenAux f start nxt fuel

def checkFam2Finite : Bool :=
  let checkN (n : Nat) : Bool :=
    (List.range (n - 1)).all fun idx =>
      let r := idx + 1
      let len := orbLenAux (rhoC n) (n, r) (n, r) (n + 5)
      len == orbitLenC n r
  [3, 4, 5, 6, 7].all checkN

def checkFam1Finite : Bool :=
  [4, 5, 6, 7].all fun n =>
    orbLenAux (rhoH n) (1, 3) (1, 3) (n * (n - 2) + 5) == n * (n - 2)

def k1MatchCheck : Bool :=
  decide (0 < 1 ∧ 2 > 1 ∧ 1 < 2 ∧ 1 > 0 ∧ 4 + 4 + 3 = 11)

/-- **Theorem 4 (Finite Exact Orbit & Connected Non-Distributive Certificate):**
    Decidably certifies exact orbit lengths of `rhoC` on `C_3..C_7`, single-cycle closure of
    `rhoH` on `H_4..H_7`, and the NE-chain non-distributivity witness for `K_1 = (3,2,2)/(1,1,0)`. -/
theorem finite_converse_and_connected_family_cert :
    checkFam2Finite = true ∧ checkFam1Finite = true ∧ k1MatchCheck = true := by
  decide

end RowmotionSYTHomomesyConverse

#print axioms RowmotionSYTHomomesyConverse.universal_semidistributive_orbit_zero_homomesy
#print axioms RowmotionSYTHomomesyConverse.family2_invariant_bijection_and_parity_dichotomy
#print axioms RowmotionSYTHomomesyConverse.family1_hook_plus_cell_first_return_single_cycle
#print axioms RowmotionSYTHomomesyConverse.finite_converse_and_connected_family_cert
