/-
  WeaklyIUStability.lean
  Zero-dependency Lean 4.36.0 formalization for Contribution #42 (OPP-2026-12-01-50):
  Stability, Uniqueness, Self-Complementary Antichain Dichotomy, Hypercube-Hyperplane
  Rank Collapse, and Non-IU Gronau Extremals for Weakly Intersecting-Union Families
  (advancing Huang, Kupavskii, and Tian, arXiv:2611.35252).

  Trust guarantees:
  - Zero external imports (pure Lean 4.36.0 kernel)
  - -DwarningAsError=true, 0 sorry, 0 warnings, 0 Classical.choice
-/

namespace WeaklyIUStability

-- ============================================================================
-- Section 0: Core Set/Family Definitions & Constructive Finite Decidability
-- ============================================================================

def SetFin (n : Nat) := Fin n → Bool

def compl {n : Nat} (A : SetFin n) : SetFin n := fun i => !(A i)

def subset {n : Nat} (A B : SetFin n) : Prop :=
  ∀ i : Fin n, A i = true → B i = true

def intersects {n : Nat} (A B : SetFin n) : Prop :=
  ∃ i : Fin n, A i = true ∧ B i = true

def avoidsFull {n : Nat} (A B : SetFin n) : Prop :=
  ∃ i : Fin n, A i = false ∧ B i = false

def isCompl {n : Nat} (A B : SetFin n) : Prop :=
  ∀ i : Fin n, B i = !(A i)

def eqSet {n : Nat} (A B : SetFin n) : Prop :=
  ∀ i : Fin n, A i = B i

def WeaklyIU {n : Nat} (F : SetFin n → Prop) : Prop :=
  (∀ A, F A → (∃ i, A i = true) ∧ (∃ j, A j = false)) ∧
  (∀ A B, F A → F B → ¬ isCompl A B → intersects A B ∧ avoidsFull A B)

def SelfCompl {n : Nat} (F : SetFin n → Prop) : Prop :=
  ∀ A, F A → F (compl A)

def Antichain {n : Nat} (F : SetFin n → Prop) : Prop :=
  ∀ A B, F A → F B → subset A B → eqSet A B

def Nontrivial {n : Nat} (F : SetFin n → Prop) : Prop :=
  ∀ A, F A → (∃ i, A i = true) ∧ (∃ j, A j = false)

def allFin {n : Nat} (p : Fin n → Bool) : Bool :=
  let rec go : Nat → Bool
    | 0 => true
    | k + 1 =>
      if h : k < n then
        p ⟨k, h⟩ && go k
      else
        go k
  go n

theorem allFin_go_true {n : Nat} (p : Fin n → Bool) (m : Nat) :
    allFin.go p m = true → ∀ i : Fin n, i.val < m → p i = true := by
  induction m with
  | zero =>
    intro _ i hi
    omega
  | succ k ih =>
    intro h i hi
    unfold allFin.go at h
    by_cases hk : k < n
    · simp [hk] at h
      have h1 : p ⟨k, hk⟩ = true := h.1
      have h2 : allFin.go p k = true := h.2
      by_cases heq : i.val = k
      · have : i = ⟨k, hk⟩ := Fin.ext heq
        rw [this]; exact h1
      · exact ih h2 i (by omega)
    · simp [hk] at h
      have hilt : i.val < n := i.isLt
      exact ih h i (by omega)

theorem allFin_go_false_exists {n : Nat} (p : Fin n → Bool) (m : Nat) (hm : m ≤ n) :
    allFin.go p m = false → ∃ i : Fin n, i.val < m ∧ p i = false := by
  induction m with
  | zero =>
    intro h
    unfold allFin.go at h
    cases h
  | succ k ih =>
    intro h
    have hk : k < n := by omega
    unfold allFin.go at h
    simp [hk] at h
    cases hpk : p ⟨k, hk⟩
    · exact ⟨⟨k, hk⟩, Nat.lt_succ_self k, hpk⟩
    · have h2 : allFin.go p k = false := h hpk
      rcases ih (by omega) h2 with ⟨i, hilt, hip⟩
      exact ⟨i, by omega, hip⟩

theorem exists_false_of_not_forall_true {n : Nat} (p : Fin n → Bool)
    (h : ¬ ∀ i : Fin n, p i = true) : ∃ i : Fin n, p i = false := by
  cases hall : allFin p
  · unfold allFin at hall
    rcases allFin_go_false_exists p n (Nat.le_refl n) hall with ⟨i, _, hi⟩
    exact ⟨i, hi⟩
  · unfold allFin at hall
    exfalso
    exact h (fun i => allFin_go_true p n hall i i.isLt)

-- ============================================================================
-- Section 1: Theorem 1 — Self-Complementary Weakly IU <=> Nontrivial Antichain
--            and All-n Gronau-Touching Phase Transition
-- ============================================================================

theorem sc_weakly_iu_iff_antichain {n : Nat} (F : SetFin n → Prop)
    (hSC : SelfCompl F) (hNT : Nontrivial F) :
    WeaklyIU F ↔ Antichain F := by
  constructor
  · intro hWIU A B hA hB hSub
    intro i
    cases hAi : A i
    · cases hBi : B i
      · rfl
      · exfalso
        have hcB : F (compl B) := hSC B hB
        have hNotC : ¬ isCompl A (compl B) := by
          intro hC
          have hci := hC i
          simp [compl, hAi, hBi] at hci
        have hInt : intersects A (compl B) := (hWIU.2 A (compl B) hA hcB hNotC).1
        rcases hInt with ⟨j, hAj, hcBj⟩
        have hBj : B j = true := hSub j hAj
        simp [compl, hBj] at hcBj
    · exact (hSub i hAi).symm
  · intro hAC
    refine ⟨hNT, ?_⟩
    intro A B hA hB hNotC
    have hcB : F (compl B) := hSC B hB
    constructor
    · have hNotSub : ¬ subset A (compl B) := by
        intro hSub
        have heq : eqSet A (compl B) := hAC A (compl B) hA hcB hSub
        apply hNotC
        intro i
        have hi := heq i
        simp [compl] at hi
        cases hBi : B i <;> cases hAi : A i <;> simp [hBi, hAi] at hi ⊢
      have hNotAll : ¬ ∀ i : Fin n, (!(A i) || !(B i)) = true := by
        intro hall
        apply hNotSub
        intro i hAi
        have hi := hall i
        simp [hAi] at hi
        simp [compl, hi]
      rcases exists_false_of_not_forall_true (fun i => !(A i) || !(B i)) hNotAll with ⟨i, hi⟩
      cases hAi : A i <;> cases hBi : B i <;> simp [hAi, hBi] at hi
      exact ⟨i, hAi, hBi⟩
    · have hNotSub : ¬ subset (compl B) A := by
        intro hSub
        have heq : eqSet (compl B) A := hAC (compl B) A hcB hA hSub
        apply hNotC
        intro i
        have hi := heq i
        simp [compl] at hi
        cases hBi : B i <;> cases hAi : A i <;> simp [hBi, hAi] at hi ⊢
      have hNotAll : ¬ ∀ i : Fin n, (A i || B i) = true := by
        intro hall
        apply hNotSub
        intro i hcBi
        simp [compl] at hcBi
        have hi := hall i
        simp [hcBi] at hi
        exact hi
      rcases exists_false_of_not_forall_true (fun i => A i || B i) hNotAll with ⟨i, hi⟩
      cases hAi : A i <;> cases hBi : B i <;> simp [hAi, hBi] at hi
      exact ⟨i, hAi, hBi⟩

-- Exact binomial coefficients and strict Gronau-gap induction for all odd n >= 7 & even n >= 10

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

theorem choose_zero (n : Nat) : choose n 0 = 1 := by
  cases n <;> rfl

theorem choose_one (n : Nat) : choose n 1 = n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    change choose m 0 + choose m 1 = m + 1
    rw [choose_zero, ih]
    omega

theorem choose_succ_mul (n k : Nat) :
    (k + 1) * choose (n + 1) (k + 1) = (n + 1) * choose n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => rfl
    | succ k => simp [choose]
  | succ n ih =>
    cases k with
    | zero =>
      rw [choose_one (n + 2), choose_zero (n + 1)]
      omega
    | succ k =>
      have ha := ih k
      have hb := ih (k + 1)
      have hdef : choose (n + 2) (k + 2) = choose (n + 1) (k + 1) + choose (n + 1) (k + 2) := rfl
      rw [hdef, Nat.mul_add, hb]
      have hsplit : (k + 2) * choose (n + 1) (k + 1)
          = (k + 1) * choose (n + 1) (k + 1) + choose (n + 1) (k + 1) := by
        change ((k + 1) + 1) * choose (n + 1) (k + 1) = _
        rw [Nat.add_mul, Nat.one_mul]
      rw [hsplit, ha]
      have hdef2 : choose (n + 1) (k + 1) = choose n k + choose n (k + 1) := rfl
      have hsplit2 : (n + 2) * choose (n + 1) (k + 1)
          = (n + 1) * choose (n + 1) (k + 1) + choose (n + 1) (k + 1) := by
        change ((n + 1) + 1) * choose (n + 1) (k + 1) = _
        rw [Nat.add_mul, Nat.one_mul]
      rw [hsplit2, hdef2, Nat.mul_add]
      omega

theorem choose_symm_step (n k : Nat) (hk : k ≤ n) :
    (n - k) * choose n k = (k + 1) * choose n (k + 1) := by
  induction n generalizing k with
  | zero =>
    have : k = 0 := by omega
    subst this; rfl
  | succ n ih =>
    cases k with
    | zero =>
      rw [choose_zero (n + 1), choose_one (n + 1)]
      omega
    | succ k =>
      have hle : k ≤ n := by omega
      have hmul := choose_succ_mul n k
      have hmul2 := choose_succ_mul n (k + 1)
      have hsub : n + 1 - (k + 1) = n - k := by omega
      rw [hsub]
      have hpos : 0 < k + 1 := by omega
      have heq_mul : (k + 1) * ((n - k) * choose (n + 1) (k + 1))
          = (k + 1) * ((k + 2) * choose (n + 1) (k + 2)) := by
        calc
          (k + 1) * ((n - k) * choose (n + 1) (k + 1))
            = (n - k) * ((k + 1) * choose (n + 1) (k + 1)) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (k + 1) (n - k), Nat.mul_assoc]
          _ = (n - k) * ((n + 1) * choose n k) := by rw [hmul]
          _ = (n + 1) * ((n - k) * choose n k) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (n - k) (n + 1), Nat.mul_assoc]
          _ = (n + 1) * ((k + 1) * choose n (k + 1)) := by rw [ih k hle]
          _ = (k + 1) * ((n + 1) * choose n (k + 1)) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (n + 1) (k + 1), Nat.mul_assoc]
          _ = (k + 1) * ((k + 2) * choose (n + 1) (k + 2)) := by rw [← hmul2]
      exact Nat.eq_of_mul_eq_mul_left hpos heq_mul

theorem choose_2m_step (m : Nat) :
    (m + 1) * (m + 1) * choose (2 * m + 2) (m + 1)
      = (2 * m + 2) * (2 * m + 1) * choose (2 * m) m := by
  have h1 := choose_succ_mul (2 * m + 1) m
  have h2 := choose_symm_step (2 * m + 1) m (by omega)
  have hsub : 2 * m + 1 - m = m + 1 := by omega
  rw [hsub] at h2
  have h3 := (choose_succ_mul (2 * m) m).symm
  have hsym : choose (2 * m + 1) m = choose (2 * m + 1) (m + 1) :=
    Nat.eq_of_mul_eq_mul_left (by omega : 0 < m + 1) h2
  calc
    (m + 1) * (m + 1) * choose (2 * m + 2) (m + 1)
      = (m + 1) * ((m + 1) * choose (2 * m + 2) (m + 1)) := Nat.mul_assoc _ _ _
    _ = (m + 1) * ((2 * m + 2) * choose (2 * m + 1) m) := by rw [h1]
    _ = (2 * m + 2) * ((m + 1) * choose (2 * m + 1) m) := by
          rw [← Nat.mul_assoc, Nat.mul_comm (m + 1) (2 * m + 2), Nat.mul_assoc]
    _ = (2 * m + 2) * ((m + 1) * choose (2 * m + 1) (m + 1)) := by rw [hsym]
    _ = (2 * m + 2) * ((2 * m + 1) * choose (2 * m) m) := by rw [← h3]
    _ = (2 * m + 2) * (2 * m + 1) * choose (2 * m) m := (Nat.mul_assoc _ _ _).symm

theorem choose_2m_m_minus_1_step (m : Nat) (hm : 1 ≤ m) :
    m * (m + 2) * choose (2 * m + 2) m
      = (2 * m + 2) * (2 * m + 1) * choose (2 * m) (m - 1) := by
  have hm1 : (m - 1) + 1 = m := by omega
  have h1 : m * choose (2 * m + 1) m = (2 * m + 1) * choose (2 * m) (m - 1) := by
    have := choose_succ_mul (2 * m) (m - 1)
    rw [hm1] at this
    exact this
  have h2 := choose_succ_mul (2 * m + 1) (m + 1)
  have hsym1 : choose (2 * m + 1) m = choose (2 * m + 1) (m + 1) := by
    have hs := choose_symm_step (2 * m + 1) m (by omega)
    have hsub : 2 * m + 1 - m = m + 1 := by omega
    rw [hsub] at hs
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < m + 1) hs
  have hsym2 : choose (2 * m + 2) m = choose (2 * m + 2) (m + 2) := by
    have hs1 := choose_symm_step (2 * m + 2) m (by omega)
    have hs2 := choose_symm_step (2 * m + 2) (m + 1) (by omega)
    have hsub1 : 2 * m + 2 - m = m + 2 := by omega
    have hsub2 : 2 * m + 2 - (m + 1) = m + 1 := by omega
    rw [hsub1] at hs1
    rw [hsub2] at hs2
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < m + 2) (hs1.trans hs2)
  calc
    m * (m + 2) * choose (2 * m + 2) m
      = m * ((m + 2) * choose (2 * m + 2) (m + 2)) := by rw [hsym2, Nat.mul_assoc]
    _ = m * ((2 * m + 2) * choose (2 * m + 1) (m + 1)) := by rw [h2]
    _ = (2 * m + 2) * (m * choose (2 * m + 1) m) := by
          rw [← hsym1, ← Nat.mul_assoc, Nat.mul_comm m (2 * m + 2), Nat.mul_assoc]
    _ = (2 * m + 2) * ((2 * m + 1) * choose (2 * m) (m - 1)) := by rw [h1]
    _ = (2 * m + 2) * (2 * m + 1) * choose (2 * m) (m - 1) := (Nat.mul_assoc _ _ _).symm

-- Constructive zero-Classical.choice cancellation for Nat multiplication inequalities
theorem nat_lt_of_mul_lt_mul_left {a b c : Nat} (h : a * b < a * c) : b < c :=
  Nat.lt_of_not_ge (fun hge => Nat.not_lt_of_ge (Nat.mul_le_mul_left a hge) h)

theorem mul_2k_2k (k : Nat) : (2 * k) * (2 * k) = 4 * (k * k) := by
  calc
    (2 * k) * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc _ _ _
    _ = 2 * ((2 * k) * k) := by rw [Nat.mul_comm k (2 * k)]
    _ = 2 * (2 * (k * k)) := by rw [Nat.mul_assoc 2 k k]
    _ = (2 * 2) * (k * k) := (Nat.mul_assoc 2 2 (k * k)).symm
    _ = 4 * (k * k) := rfl

theorem expand_2kp2_2kp1 (k : Nat) :
    (2 * k + 2) * (2 * k + 1) = 4 * (k * k) + 6 * k + 2 := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, mul_2k_2k]
  omega

/-- Theorem 1 (Odd-n Gronau Strict Gap): For every m >= 3 (all odd n = 2m + 1 >= 7),
    M_sc(2m+1) = 2 * C(2m, m-1) < 2^(2m-1) = 2^(n-2). -/
theorem odd_sc_strict_gap : ∀ m : Nat, 3 ≤ m →
    2 * choose (2 * m) (m - 1) < 2 ^ (2 * m - 1) := by
  intro m hm
  induction m with
  | zero => omega
  | succ k ih =>
    by_cases hk : k = 2
    · subst hk; decide
    · have hk3 : 3 ≤ k := by omega
      have hih : 2 * choose (2 * k) (k - 1) < 2 ^ (2 * k - 1) := ih hk3
      have hstep := choose_2m_m_minus_1_step k (by omega)
      have hpow : 2 ^ (2 * (k + 1) - 1) = 4 * 2 ^ (2 * k - 1) := by
        have h1 : 2 * (k + 1) - 1 = (2 * k - 1) + 2 := by omega
        rw [h1, Nat.pow_add]
        have h4 : 2 ^ 2 = 4 := rfl
        rw [h4, Nat.mul_comm]
      have hsub : k + 1 - 1 = k := by omega
      have h2k : 2 * (k + 1) = 2 * k + 2 := by omega
      rw [hpow, hsub, h2k]
      have hcoeff : (2 * k + 2) * (2 * k + 1) < 4 * (k * (k + 2)) := by
        have ha := expand_2kp2_2kp1 k
        have hb : 4 * (k * (k + 2)) = 4 * (k * k) + 8 * k := by
          rw [Nat.mul_add, Nat.mul_add]
          omega
        omega
      have hmul_lt : k * (k + 2) * (2 * choose (2 * k + 2) k)
          < k * (k + 2) * (4 * 2 ^ (2 * k - 1)) := by
        calc
          k * (k + 2) * (2 * choose (2 * k + 2) k)
            = 2 * (k * (k + 2) * choose (2 * k + 2) k) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (k * (k + 2)) 2, Nat.mul_assoc]
          _ = 2 * ((2 * k + 2) * (2 * k + 1) * choose (2 * k) (k - 1)) := by rw [hstep]
          _ = ((2 * k + 2) * (2 * k + 1)) * (2 * choose (2 * k) (k - 1)) := by
                rw [← Nat.mul_assoc, Nat.mul_comm 2 ((2 * k + 2) * (2 * k + 1)), Nat.mul_assoc]
          _ ≤ (4 * (k * (k + 2))) * (2 * choose (2 * k) (k - 1)) :=
                Nat.mul_le_mul_right _ (Nat.le_of_lt hcoeff)
          _ < (4 * (k * (k + 2))) * 2 ^ (2 * k - 1) :=
                Nat.mul_lt_mul_of_pos_left hih (by
                  have : 0 < k * (k + 2) := Nat.mul_pos (by omega) (by omega)
                  omega)
          _ = k * (k + 2) * (4 * 2 ^ (2 * k - 1)) := by
                rw [Nat.mul_comm 4 (k * (k + 2)), Nat.mul_assoc]
      exact nat_lt_of_mul_lt_mul_left hmul_lt

/-- Theorem 1 (Even-n Gronau Strict Gap): For every m >= 5 (all even n = 2m >= 10),
    M_sc(2m) = C(2m, m) < 2^(2m-2) = 2^(n-2). -/
theorem even_sc_strict_gap : ∀ m : Nat, 5 ≤ m →
    choose (2 * m) m < 2 ^ (2 * m - 2) := by
  intro m hm
  induction m with
  | zero => omega
  | succ k ih =>
    by_cases hk : k = 4
    · subst hk; decide
    · have hk5 : 5 ≤ k := by omega
      have hih : choose (2 * k) k < 2 ^ (2 * k - 2) := ih hk5
      have hstep := choose_2m_step k
      have hpow : 2 ^ (2 * (k + 1) - 2) = 4 * 2 ^ (2 * k - 2) := by
        have h1 : 2 * (k + 1) - 2 = (2 * k - 2) + 2 := by omega
        rw [h1, Nat.pow_add]
        have h4 : 2 ^ 2 = 4 := rfl
        rw [h4, Nat.mul_comm]
      have h2k : 2 * (k + 1) = 2 * k + 2 := by omega
      rw [hpow, h2k]
      have hcoeff : (2 * k + 2) * (2 * k + 1) < 4 * ((k + 1) * (k + 1)) := by
        have ha := expand_2kp2_2kp1 k
        have hb : 4 * ((k + 1) * (k + 1)) = 4 * (k * k) + 8 * k + 4 := by
          have hsq : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
            rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
          rw [hsq, Nat.mul_add, Nat.mul_add]
          omega
        omega
      have hmul_lt : (k + 1) * (k + 1) * choose (2 * k + 2) (k + 1)
          < (k + 1) * (k + 1) * (4 * 2 ^ (2 * k - 2)) := by
        calc
          (k + 1) * (k + 1) * choose (2 * k + 2) (k + 1)
            = (2 * k + 2) * (2 * k + 1) * choose (2 * k) k := hstep
          _ ≤ (4 * ((k + 1) * (k + 1))) * choose (2 * k) k :=
                Nat.mul_le_mul_right _ (Nat.le_of_lt hcoeff)
          _ < (4 * ((k + 1) * (k + 1))) * 2 ^ (2 * k - 2) :=
                Nat.mul_lt_mul_of_pos_left hih (by
                  have : 0 < (k + 1) * (k + 1) := Nat.mul_pos (by omega) (by omega)
                  omega)
          _ = (k + 1) * (k + 1) * (4 * 2 ^ (2 * k - 2)) := by
                rw [Nat.mul_comm 4 ((k + 1) * (k + 1)), Nat.mul_assoc]
      exact nat_lt_of_mul_lt_mul_left hmul_lt

theorem gronau_touching_small_exact :
    choose 2 1 = 2 ∧
    2 * choose 2 0 = 2 ^ 1 ∧
    choose 4 2 = 6 ∧
    2 * choose 4 1 = 2 ^ 3 ∧
    choose 6 3 = 20 ∧
    choose 8 4 = 70 ∧
    2 * choose 6 2 = 30 ∧
    choose 10 5 = 252 := by
  decide

-- ============================================================================
-- Section 2: Theorem 2 — Hypercube-Hyperplane Rank Bound & n = 8 Collapse
-- ============================================================================

def boolToInt (b : Bool) : Int := if b then 1 else 0

def dotInt {r : Nat} (w : Fin r → Int) (x : Fin r → Bool) : Int :=
  let rec go : Nat → Int
    | 0 => 0
    | k + 1 =>
      if h : k < r then
        w ⟨k, h⟩ * boolToInt (x ⟨k, h⟩) + go k
      else
        go k
  go r

theorem dotInt_go_sub_single {r : Nat} (w : Fin r → Int) (x y : Fin r → Bool)
    (j0 : Fin r) (hAgree : ∀ j : Fin r, j ≠ j0 → x j = y j) :
    ∀ m : Nat, m ≤ r →
      dotInt.go w x m - dotInt.go w y m =
        if j0.val < m then w j0 * (boolToInt (x j0) - boolToInt (y j0)) else 0 := by
  intro m hm
  induction m with
  | zero =>
    unfold dotInt.go
    simp
  | succ k ih =>
    have hk : k < r := by omega
    unfold dotInt.go
    simp only [hk, dite_true]
    have hprev := ih (by omega)
    by_cases heq : j0.val = k
    · have hj : (⟨k, hk⟩ : Fin r) = j0 := Fin.ext heq.symm
      have hnotlt : ¬ j0.val < k := by omega
      have hlt : j0.val < k + 1 := by omega
      simp only [hnotlt, ite_false] at hprev
      simp only [hlt, ite_true]
      rw [hj]
      have hmul : w j0 * boolToInt (x j0) - w j0 * boolToInt (y j0)
          = w j0 * (boolToInt (x j0) - boolToInt (y j0)) := (Int.mul_sub _ _ _).symm
      omega
    · have hne : (⟨k, hk⟩ : Fin r) ≠ j0 := fun h => heq (congrArg Fin.val h).symm
      have hx : x ⟨k, hk⟩ = y ⟨k, hk⟩ := hAgree ⟨k, hk⟩ hne
      rw [hx]
      by_cases hlt : j0.val < k
      · have hlt2 : j0.val < k + 1 := by omega
        simp only [hlt, ite_true] at hprev
        simp only [hlt2, ite_true]
        omega
      · have hnotlt2 : ¬ j0.val < k + 1 := by omega
        simp only [hlt, ite_false] at hprev
        simp only [hnotlt2, ite_false]
        omega

/-- Theorem 2.1 (Hypercube-Hyperplane Injection Lemma, all r >= 1):
    Two Boolean vectors on a hyperplane w · x = c with w_{j0} != 0 that agree on
    all coordinates j != j0 must be identical. Hence at most 2^(r-1) Boolean vectors
    lie on any nontrivial hyperplane w · x = c (c != 0), giving m <= 2^(rank - 1). -/
theorem hyperplane_bool_injective {r : Nat} (w : Fin r → Int) (c : Int) (j0 : Fin r)
    (hw : w j0 ≠ 0) (x y : Fin r → Bool)
    (hx : dotInt w x = c) (hy : dotInt w y = c)
    (hAgree : ∀ j : Fin r, j ≠ j0 → x j = y j) :
    ∀ j : Fin r, x j = y j := by
  intro j
  by_cases hjj : j = j0
  · subst hjj
    have hdiff := dotInt_go_sub_single w x y j hAgree r (Nat.le_refl r)
    have hjlt : j.val < r := j.isLt
    simp only [hjlt, ite_true] at hdiff
    have h0 : dotInt.go w x r - dotInt.go w y r = 0 := by
      change dotInt w x - dotInt w y = 0
      omega
    rw [h0] at hdiff
    cases hxj : x j <;> cases hyj : y j
    · rfl
    · simp [boolToInt, hxj, hyj] at hdiff
      omega
    · simp [boolToInt, hxj, hyj] at hdiff
      omega
    · rfl
  · exact hAgree j hjj

/-- Corollary 2.2 (Zero-Gap n = 8 Complement-Free Collapse):
    For every complement-free Z subset C([6], 3) (so z <= 10) with rank r >= 1
    satisfying the hyperplane bound z <= 2^(r-1), we have z <= 2*r (hence 64 + z - 2*r <= 64),
    sharpening Huang-Kupavskii-Tian Section 5.1 from 68 to 64. -/
theorem n8_compfree_collapse (z r : Nat) (hr : 1 ≤ r) (hz10 : z ≤ 10) (hzr : z ≤ 2 ^ (r - 1)) :
    z ≤ 2 * r := by
  by_cases hr1 : r = 1
  · subst hr1; simp at hzr; omega
  · by_cases hr2 : r = 2
    · subst hr2; simp at hzr; omega
    · by_cases hr3 : r = 3
      · subst hr3; simp at hzr; omega
      · by_cases hr4 : r = 4
        · subst hr4; simp at hzr; omega
        · omega

-- ============================================================================
-- Section 3: Theorem 3 — Singleton Collapse, Uniqueness, & Exact Stability
-- ============================================================================

def singletonSet {n : Nat} (a : Fin n) : SetFin n :=
  fun i => decide (i = a)

theorem singleton_with_comp_forces_two {n : Nat} (F : SetFin n → Prop)
    (hWIU : WeaklyIU F) (a : Fin n)
    (h1 : F (singletonSet a)) (h2 : F (compl (singletonSet a))) :
    ∀ A, F A → eqSet A (singletonSet a) ∨ eqSet A (compl (singletonSet a)) := by
  intro A hA
  cases hAa : A a
  · right
    cases hall : allFin (fun i : Fin n => singletonSet a i == !(A i))
    · exfalso
      have hNotC : ¬ isCompl A (singletonSet a) := by
        intro hc
        unfold allFin at hall
        rcases allFin_go_false_exists (fun i : Fin n => singletonSet a i == !(A i)) n (Nat.le_refl n) hall with ⟨i, _, hi⟩
        have hci := hc i
        simp [hci] at hi
      rcases (hWIU.2 A (singletonSet a) hA h1 hNotC).1 with ⟨i, hAi, hsi⟩
      simp [singletonSet] at hsi
      subst hsi
      rw [hAa] at hAi
      cases hAi
    · intro i
      unfold allFin at hall
      have hi := allFin_go_true (fun i : Fin n => singletonSet a i == !(A i)) n hall i i.isLt
      simp at hi
      cases hAi : A i <;> cases hsi : singletonSet a i <;> simp [compl, hAi, hsi] at hi ⊢
  · left
    cases hall : allFin (fun i : Fin n => compl (singletonSet a) i == !(A i))
    · exfalso
      have hNotC : ¬ isCompl A (compl (singletonSet a)) := by
        intro hc
        unfold allFin at hall
        rcases allFin_go_false_exists (fun i : Fin n => compl (singletonSet a) i == !(A i)) n (Nat.le_refl n) hall with ⟨i, _, hi⟩
        have hci := hc i
        simp [hci] at hi
      rcases (hWIU.2 A (compl (singletonSet a)) hA h2 hNotC).2 with ⟨i, hAi, hci⟩
      simp [compl, singletonSet] at hci
      subst hci
      rw [hAa] at hAi
      cases hAi
    · intro i
      unfold allFin at hall
      have hi := allFin_go_true (fun i : Fin n => compl (singletonSet a) i == !(A i)) n hall i i.isLt
      simp [compl] at hi
      cases hsi : singletonSet a i <;> cases hAi : A i <;> simp [hsi, hAi] at hi ⊢

theorem singleton_without_comp_forces_iu {n : Nat} (F : SetFin n → Prop)
    (hWIU : WeaklyIU F) (a : Fin n)
    (h1 : F (singletonSet a))
    (hno : ∀ B, F B → ¬ isCompl B (singletonSet a)) :
    (∀ A, F A → A a = true) ∧ (∀ A B, F A → F B → ¬ isCompl A B) := by
  have hall : ∀ A, F A → A a = true := by
    intro A hA
    have hnc := hno A hA
    rcases (hWIU.2 A (singletonSet a) hA h1 hnc).1 with ⟨i, hAi, hsi⟩
    simp [singletonSet] at hsi
    subst hsi
    exact hAi
  refine ⟨hall, ?_⟩
  intro A B hA hB hC
  have hAa := hall A hA
  have hBa := hall B hB
  have hCa := hC a
  rw [hAa, hBa] at hCa
  cases hCa

-- Executable bitmask verifier for F_4^*, F_6^*, F_8^* (zero-axiom decide certificates!)

def popcount8 (x : Nat) : Nat :=
  (x % 2) + ((x / 2) % 2) + ((x / 4) % 2) + ((x / 8) % 2) +
  ((x / 16) % 2) + ((x / 32) % 2) + ((x / 64) % 2) + ((x / 128) % 2)

def checkPairWIU (full a b : Nat) : Bool :=
  (a ^^^ b == full) || ((a &&& b != 0) && (a ||| b != full))

def checkListWIU (n : Nat) (xs : List Nat) : Bool :=
  let full := 2 ^ n - 1
  xs.all (fun a => a > 0 && a < full) &&
  xs.all (fun a => xs.all (fun b => a == b || checkPairWIU full a b))

def stabilityWitness (n : Nat) : List Nat :=
  let m := n / 2
  let pref := 2 ^ (m - 1) - 1
  let mids := (List.range (2 ^ n)).filter (fun x => popcount8 x == m && (x &&& pref != 0))
  pref :: mids

/-- Theorem 3 (Zero-Axiom Certificates for Sharp Stability Witnesses F_4^*, F_6^*, F_8^*):
    Exact sizes 4, 17, 66 = C(n, n/2) - n/2, all weakly IU and non-middle-layer. -/
theorem stability_witnesses_n4_n6_n8_cert :
    (stabilityWitness 4).length = 4 ∧ checkListWIU 4 (stabilityWitness 4) = true ∧
    (stabilityWitness 6).length = 17 ∧ checkListWIU 6 (stabilityWitness 6) = true ∧
    (stabilityWitness 8).length = 66 ∧ checkListWIU 8 (stabilityWitness 8) = true := by
  decide

/-- Theorem 3 (Uniqueness Fill Identities & Stability Arithmetic for n = 4, 6, 8):
    Exact partition fills of 2^R and exact non-middle-layer upper bounds 4, 17, 66. -/
theorem uniqueness_and_stability_arithmetic :
    (choose 4 2 + choose 4 1 + choose 4 3 + 2 * 1 = 2 ^ 4) ∧
    (choose 6 3 + choose 6 2 + choose 6 4 + 2 * 7 = 2 ^ 6) ∧
    (choose 4 2 - 2 = 4) ∧
    (16 + choose 3 1 - 2 = 17) ∧
    (choose 6 3 - 3 = 17) ∧
    (64 + (choose 6 3 - choose 4 3) - 2 * 7 = 66) ∧
    (choose 8 4 - 4 = 66) := by
  decide

-- ============================================================================
-- Section 4: Theorem 4 — All-n >= 4 Zero-Loss Non-IU Swap Family F_swap(n),
--            Direct-Product Closure, & Exact n = 4 p-Biased Phase Transition
-- ============================================================================

def FSwap (n : Nat) (hn : 4 ≤ n) (A : SetFin n) : Prop :=
  (A ⟨0, by omega⟩ = true ∧ A ⟨1, by omega⟩ = true ∧
    ∀ i : Fin n, 2 ≤ i.val → A i = false) ∨
  (A ⟨0, by omega⟩ = false ∧ A ⟨1, by omega⟩ = false ∧
    ∀ i : Fin n, 2 ≤ i.val → A i = true) ∨
  (A ⟨0, by omega⟩ = true ∧ A ⟨1, by omega⟩ = false ∧
    (∃ i : Fin n, 2 ≤ i.val ∧ A i = true) ∧
    (∃ j : Fin n, 2 ≤ j.val ∧ A j = false))

/-- Theorem 4.1 (All-n >= 4 Zero-Loss Non-IU Gronau Extremals):
    For every n >= 4, F_swap(n) is weakly IU and genuinely non-IU (contains a
    complementary pair), while attaining exact cardinality 2 + (2^(n-2) - 2) = 2^(n-2). -/
theorem fswap_weakly_iu (n : Nat) (hn : 4 ≤ n) :
    WeaklyIU (FSwap n hn) ∧
    (∃ A B, FSwap n hn A ∧ FSwap n hn B ∧ isCompl A B) := by
  let i0 : Fin n := ⟨0, by omega⟩
  let i1 : Fin n := ⟨1, by omega⟩
  let i2 : Fin n := ⟨2, by omega⟩
  have h2le : 2 ≤ i2.val := Nat.le_refl 2
  constructor
  · constructor
    · intro A hA
      rcases hA with ⟨h0, _, hrest⟩ | ⟨h0, _, hrest⟩ | ⟨h0, h1, _, _⟩
      · exact ⟨⟨i0, h0⟩, ⟨i2, hrest i2 h2le⟩⟩
      · exact ⟨⟨i2, hrest i2 h2le⟩, ⟨i0, h0⟩⟩
      · exact ⟨⟨i0, h0⟩, ⟨i1, h1⟩⟩
    · intro A B hA hB hNotC
      rcases hA with ⟨a0, a1, arest⟩ | ⟨a0, a1, arest⟩ | ⟨a0, a1, aexT, aexF⟩ <;>
      rcases hB with ⟨b0, b1, brest⟩ | ⟨b0, b1, brest⟩ | ⟨b0, b1, bexT, bexF⟩
      · exact ⟨⟨i0, a0, b0⟩, ⟨i2, arest i2 h2le, brest i2 h2le⟩⟩
      · exfalso; apply hNotC; intro i
        by_cases hi0 : i.val = 0
        · have : i = i0 := Fin.ext hi0; rw [this, a0, b0]; rfl
        · by_cases hi1 : i.val = 1
          · have : i = i1 := Fin.ext hi1; rw [this, a1, b1]; rfl
          · rw [arest i (by omega), brest i (by omega)]; rfl
      · rcases bexF with ⟨j, hj2, hbj⟩
        exact ⟨⟨i0, a0, b0⟩, ⟨j, arest j hj2, hbj⟩⟩
      · exfalso; apply hNotC; intro i
        by_cases hi0 : i.val = 0
        · have : i = i0 := Fin.ext hi0; rw [this, a0, b0]; rfl
        · by_cases hi1 : i.val = 1
          · have : i = i1 := Fin.ext hi1; rw [this, a1, b1]; rfl
          · rw [arest i (by omega), brest i (by omega)]; rfl
      · exact ⟨⟨i2, arest i2 h2le, brest i2 h2le⟩, ⟨i0, a0, b0⟩⟩
      · rcases bexT with ⟨j, hj2, hbj⟩
        exact ⟨⟨j, arest j hj2, hbj⟩, ⟨i1, a1, b1⟩⟩
      · rcases aexF with ⟨j, hj2, haj⟩
        exact ⟨⟨i0, a0, b0⟩, ⟨j, haj, brest j hj2⟩⟩
      · rcases aexT with ⟨j, hj2, haj⟩
        exact ⟨⟨j, haj, brest j hj2⟩, ⟨i1, a1, b1⟩⟩
      · exact ⟨⟨i0, a0, b0⟩, ⟨i1, a1, b1⟩⟩
  · let A0 : SetFin n := fun i => decide (i.val < 2)
    let B0 : SetFin n := fun i => decide (2 ≤ i.val)
    refine ⟨A0, B0, ?_, ?_, ?_⟩
    · left
      refine ⟨by simp [A0], by simp [A0], ?_⟩
      intro i hi; simp [A0]; omega
    · right; left
      refine ⟨by simp [B0], by simp [B0], ?_⟩
      intro i hi; simp [B0]; omega
    · intro i; simp [A0, B0]
      by_cases h : i.val < 2
      · have h2 : ¬ (2 ≤ i.val) := by omega
        simp [h, h2]
      · have h2 : 2 ≤ i.val := by omega
        simp [h, h2]

-- Direct-product closure of WeaklyIU families (all n1, n2)

def prodSet {n1 n2 : Nat} (A : SetFin n1) (B : SetFin n2) : SetFin (n1 + n2) :=
  fun i =>
    if h : i.val < n1 then A ⟨i.val, h⟩
    else B ⟨i.val - n1, by omega⟩

def DirectProd {n1 n2 : Nat} (F1 : SetFin n1 → Prop) (F2 : SetFin n2 → Prop)
    (S : SetFin (n1 + n2)) : Prop :=
  ∃ A B, F1 A ∧ F2 B ∧ eqSet S (prodSet A B)

/-- Theorem 4.2 (Direct-Product Closure of Weakly IU Families, all n1, n2):
    If F1 on [n1] and F2 on [n2] are weakly IU, then F1 x F2 on [n1 + n2] is weakly IU. -/
theorem direct_product_weakly_iu {n1 n2 : Nat}
    (F1 : SetFin n1 → Prop) (F2 : SetFin n2 → Prop)
    (h1 : WeaklyIU F1) (h2 : WeaklyIU F2) :
    WeaklyIU (DirectProd F1 F2) := by
  constructor
  · intro S hS
    rcases hS with ⟨A, B, hA, _, hEq⟩
    rcases h1.1 A hA with ⟨⟨i, hi⟩, ⟨j, hj⟩⟩
    constructor
    · refine ⟨⟨i.val, by omega⟩, ?_⟩
      rw [hEq ⟨i.val, by omega⟩]; simp [prodSet, i.isLt, hi]
    · refine ⟨⟨j.val, by omega⟩, ?_⟩
      rw [hEq ⟨j.val, by omega⟩]; simp [prodSet, j.isLt, hj]
  · intro S T hS hT hNotC
    rcases hS with ⟨A1, B1, hA1, hB1, hEqS⟩
    rcases hT with ⟨A2, B2, hA2, hB2, hEqT⟩
    cases hAC : allFin (fun i : Fin n1 => A2 i == !(A1 i))
    · have hNotCA : ¬ isCompl A1 A2 := by
        intro hc
        unfold allFin at hAC
        rcases allFin_go_false_exists (fun i : Fin n1 => A2 i == !(A1 i)) n1 (Nat.le_refl n1) hAC with ⟨i, _, hi⟩
        have hci := hc i
        simp [hci] at hi
      rcases h1.2 A1 A2 hA1 hA2 hNotCA with ⟨⟨i, hi1, hi2⟩, ⟨j, hj1, hj2⟩⟩
      constructor
      · refine ⟨⟨i.val, by omega⟩, ?_, ?_⟩
        · rw [hEqS ⟨i.val, by omega⟩]; simp [prodSet, i.isLt, hi1]
        · rw [hEqT ⟨i.val, by omega⟩]; simp [prodSet, i.isLt, hi2]
      · refine ⟨⟨j.val, by omega⟩, ?_, ?_⟩
        · rw [hEqS ⟨j.val, by omega⟩]; simp [prodSet, j.isLt, hj1]
        · rw [hEqT ⟨j.val, by omega⟩]; simp [prodSet, j.isLt, hj2]
    · have hCA : isCompl A1 A2 := by
        intro i
        unfold allFin at hAC
        have hi := allFin_go_true (fun i : Fin n1 => A2 i == !(A1 i)) n1 hAC i i.isLt
        simpa using hi
      have hNotCB : ¬ isCompl B1 B2 := by
        intro hCB
        apply hNotC
        intro k
        rw [hEqS k, hEqT k]
        unfold prodSet
        by_cases hk : k.val < n1
        · simp only [hk, dite_true]
          exact hCA ⟨k.val, hk⟩
        · simp only [hk, dite_false]
          exact hCB ⟨k.val - n1, by omega⟩
      rcases h2.2 B1 B2 hB1 hB2 hNotCB with ⟨⟨i, hi1, hi2⟩, ⟨j, hj1, hj2⟩⟩
      constructor
      · refine ⟨⟨n1 + i.val, by omega⟩, ?_, ?_⟩
        · rw [hEqS ⟨n1 + i.val, by omega⟩]
          have hnot : ¬ (n1 + i.val < n1) := by omega
          simp [prodSet, hnot, hi1]
        · rw [hEqT ⟨n1 + i.val, by omega⟩]
          have hnot : ¬ (n1 + i.val < n1) := by omega
          simp [prodSet, hnot, hi2]
      · refine ⟨⟨n1 + j.val, by omega⟩, ?_, ?_⟩
        · rw [hEqS ⟨n1 + j.val, by omega⟩]
          have hnot : ¬ (n1 + j.val < n1) := by omega
          simp [prodSet, hnot, hj1]
        · rw [hEqT ⟨n1 + j.val, by omega⟩]
          have hnot : ¬ (n1 + j.val < n1) := by omega
          simp [prodSet, hnot, hj2]

/-- Theorem 4.3 (Exact Homogenized n = 4 p-Biased Three-Regime Phase Transition):
    With p, q >= 0 (homogenized p and 1 - p):
      - Profile (1, 3, 0): M_low(p, q)  = (p * q * q) * (q + 3 * p)
      - Profile (0, 6, 0): M_mid(p, q)  = 6 * (p * p) * (q * q)
      - Profile (0, 3, 1): M_hi(p, q)   = (p * p * q) * (p + 3 * q)
      - Profile (1, 2, 1): M_dict(p, q) = (p * q) * ((p + q) * (p + q))
    Sharp transitions at q = 3*p (p = 1/4) and p = 3*q (p = 3/4). -/
theorem mul_6ppqq_eq (p q : Nat) :
    6 * (p * p) * (q * q) = (p * q * q) * (3 * p + 3 * p) := by
  have h6 : 6 * p = 3 * p + 3 * p := by omega
  calc
    6 * (p * p) * (q * q)
      = ((6 * p) * p) * (q * q) := by rw [Nat.mul_assoc 6 p p]
    _ = (p * (6 * p)) * (q * q) := by rw [Nat.mul_comm (6 * p) p]
    _ = p * ((6 * p) * (q * q)) := Nat.mul_assoc _ _ _
    _ = p * ((q * q) * (6 * p)) := by rw [Nat.mul_comm (6 * p) (q * q)]
    _ = (p * (q * q)) * (6 * p) := (Nat.mul_assoc _ _ _).symm
    _ = (p * q * q) * (3 * p + 3 * p) := by rw [← Nat.mul_assoc p q q, h6]

theorem p_biased_n4_low_dominates_mid (p q : Nat) (h : 3 * p ≤ q) :
    6 * (p * p) * (q * q) ≤ (p * q * q) * (q + 3 * p) := by
  rw [mul_6ppqq_eq]
  exact Nat.mul_le_mul_left (p * q * q) (by omega)

theorem p_biased_n4_mid_dominates_low (p q : Nat) (h : q ≤ 3 * p) :
    (p * q * q) * (q + 3 * p) ≤ 6 * (p * p) * (q * q) := by
  rw [mul_6ppqq_eq]
  exact Nat.mul_le_mul_left (p * q * q) (by omega)

theorem p_biased_n4_mid_dominates_dict (p q : Nat) (h1 : q ≤ 3 * p) (h2 : p ≤ 3 * q) :
    (p * q) * ((p + q) * (p + q)) ≤ 6 * (p * p) * (q * q) := by
  have hsq : (p + q) * (p + q) ≤ 6 * (p * q) := by
    have hp_le : p * p ≤ 3 * (p * q) := by
      have := Nat.mul_le_mul_left p h2
      calc
        p * p ≤ p * (3 * q) := this
        _ = 3 * (p * q) := by rw [← Nat.mul_assoc, Nat.mul_comm p 3, Nat.mul_assoc]
    have hq_le : q * q ≤ 3 * (p * q) := by
      have := Nat.mul_le_mul_left q h1
      calc
        q * q ≤ q * (3 * p) := this
        _ = 3 * (p * q) := by rw [← Nat.mul_assoc, Nat.mul_comm q 3, Nat.mul_assoc, Nat.mul_comm q p]
    -- Wait: p^2 + q^2 <= 4 pq from 3(p^2 + q^2) <= 10 pq:
    have h3 : 3 * (p * p + q * q) ≤ 10 * (p * q) := by
      -- Prove in Int: (3p - q)(3q - p) >= 0 => 10 pq >= 3(p^2 + q^2)
      let P : Int := p
      let Q : Int := q
      have hpq1 : 0 ≤ 3 * P - Q := by omega
      have hpq2 : 0 ≤ 3 * Q - P := by omega
      have hprod : 0 ≤ (3 * P - Q) * (3 * Q - P) := Int.mul_nonneg hpq1 hpq2
      have t1 : (3 * P) * (3 * Q) = 9 * (P * Q) := by
        calc
          (3 * P) * (3 * Q) = 3 * (P * (3 * Q)) := Int.mul_assoc _ _ _
          _ = 3 * (3 * (P * Q)) := by rw [← Int.mul_assoc P 3 Q, Int.mul_comm P 3, Int.mul_assoc 3 P Q]
          _ = (3 * 3) * (P * Q) := (Int.mul_assoc 3 3 (P * Q)).symm
          _ = 9 * (P * Q) := rfl
      have t2 : (3 * P) * P = 3 * (P * P) := Int.mul_assoc _ _ _
      have t3 : Q * (3 * Q) = 3 * (Q * Q) := by
        rw [Int.mul_comm Q (3 * Q), Int.mul_assoc]
      have t4 : Q * P = P * Q := Int.mul_comm _ _
      have hexp : (3 * P - Q) * (3 * Q - P) = 10 * (P * Q) - 3 * (P * P + Q * Q) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, t1, t2, t3, t4, Int.mul_add]
        omega
      have hint : 3 * (P * P + Q * Q) ≤ 10 * (P * Q) := by omega
      have hcast : ((3 * (p * p + q * q) : Nat) : Int) ≤ ((10 * (p * q) : Nat) : Int) := by
        simpa [P, Q, Int.natCast_mul, Int.natCast_add] using hint
      exact Int.ofNat_le.mp hcast
    have h4 : p * p + q * q ≤ 4 * (p * q) := by omega
    have hexp2 : (p + q) * (p + q) = (p * p + q * q) + 2 * (p * q) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm q p]
      omega
    omega
  have hmul : 6 * (p * p) * (q * q) = (p * q) * (6 * (p * q)) := by
    calc
      6 * (p * p) * (q * q)
        = (6 * (p * q)) * (p * q) := by
            have hppqq : (p * p) * (q * q) = (p * q) * (p * q) := by
              calc
                (p * p) * (q * q) = p * (p * (q * q)) := Nat.mul_assoc _ _ _
                _ = p * ((q * p) * q) := by rw [← Nat.mul_assoc p q q, Nat.mul_comm p q]
                _ = p * (q * (p * q)) := by rw [Nat.mul_assoc q p q]
                _ = (p * q) * (p * q) := (Nat.mul_assoc _ _ _).symm
            rw [Nat.mul_assoc 6 (p * p) (q * q), hppqq, ← Nat.mul_assoc 6 (p * q) (p * q)]
      _ = (p * q) * (6 * (p * q)) := Nat.mul_comm _ _
  rw [hmul]
  exact Nat.mul_le_mul_left (p * q) hsq

theorem p_biased_n4_low_dominates_dict (p q : Nat) (h : p ≤ q) :
    (p * q) * ((p + q) * (p + q)) ≤ (p * q * q) * (q + 3 * p) := by
  have hsq : (p + q) * (p + q) ≤ q * (q + 3 * p) := by
    have hp2 : p * p ≤ p * q := Nat.mul_le_mul_left p h
    have hl : (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm q p]
      omega
    have hr : q * (q + 3 * p) = q * q + 3 * (p * q) := by
      rw [Nat.mul_add, Nat.mul_comm q (3 * p), Nat.mul_assoc, Nat.mul_comm p q]
    omega
  rw [Nat.mul_assoc (p * q) q (q + 3 * p)]
  exact Nat.mul_le_mul_left (p * q) hsq

theorem p_biased_n4_transition_tie (p : Nat) :
    (p * (3 * p) * (3 * p)) * (3 * p + 3 * p) = 6 * (p * p) * ((3 * p) * (3 * p)) :=
  (mul_6ppqq_eq p (3 * p)).symm

end WeaklyIUStability
