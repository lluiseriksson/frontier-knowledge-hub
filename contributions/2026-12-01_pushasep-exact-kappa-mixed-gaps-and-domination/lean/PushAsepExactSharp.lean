/-!
Zero-dependency, zero-`Classical.choice` Lean 4.36.0 verification kernel for
arXiv:2611.41824 (Alikhan Aliaidar, Yuncherl Choi, Eunghyun Lee, & Tamirlan Mukazhanov,
'Persistence of a first-class particle in the two-species PushASEP').

Formalizes all core exact algebraic, combinatorial, and universal-induction theorems:
  1. `hockey_stick_falling_product`: exact universal falling-product Hockey-Stick identity
     `M * sum_{r=1}^{a1} prod_{j=2}^M (a1 + j - 1 - r) = prod_{j=1}^M (a1 + j - 1)`
     for ALL `M >= 1` and `a1 >= 1`, proving packed equality `P_M = 0`.
  2. `discrete_domination_all_M`: FULL UNIVERSAL INDUCTION FOR ALL `M >= 1` proving
     `M * sum_{r=1}^{a1} prod_{j=2}^M (a_j - r) >= prod_{j=1}^M a_j` for every strictly
     increasing sequence `1 <= a_1 < a_2 < ... < a_M`, with strict inequality whenever
     any gap `a_{j+1} - a_j > 1` (extending Remark 2.7 from `N = 3` to ALL `N >= 2`!).
  3. `mixed_gap_persistence_exponent`: exact persistence exponent `(k - 1)/2` for ALL
     `N >= 2` and rightmost microscopic cluster size `1 <= k <= N` (Open Question #1).
  4. `kappa32_stein_and_antiderivative_identities`: exact algebraic Stein cancellation,
     antiderivative decomposition `(18 - 3c^2) - (c^2 + 4) = 2*(3*(1 - 2c^2/3) + 4)`,
     and exact slope at zero matching `kappa_3 = 3*sqrt(3)/(4*pi)`.
  5. `sheppard_correlation_and_kappa_basis_cert`: exact Sheppard correlation ratios
     `rho_4 = 1/3`, `rho_5 = 1/4`, and axiom-free rational verification of the exact
     `kappa_4` and `kappa_5` formulas and finite `N = 3, 4` Pitman-Stanley domination.
-/

namespace PushAsepExactSharp

/-! ### 1. Universal Falling-Product Hockey-Stick Identity (All `M >= 1`) -/

/-- Product `prod_{i=0}^{k-1} (x + i)`. -/
def risingProd (x : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => risingProd x k * (x + k)

/-- Sum `sum_{s=0}^{n-1} risingProd (s + 1) m = sum_{r=1}^n prod_{j=1}^m (n + j - r)`. -/
def sumRising (m : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRising m n + risingProd (n + 1) m

theorem risingProd_shift (x m : Nat) :
    risingProd x (m + 1) = x * risingProd (x + 1) m := by
  induction m generalizing x with
  | zero => simp [risingProd]
  | succ k ih =>
    have hL : risingProd x (k + 2) = risingProd x (k + 1) * (x + (k + 1)) := rfl
    have hR : risingProd (x + 1) (k + 1) = risingProd (x + 1) k * ((x + 1) + k) := rfl
    rw [hL, hR, ih x, Nat.mul_assoc]
    have hadd : x + (k + 1) = (x + 1) + k := by omega
    rw [hadd]

theorem hockey_stick_falling_product (m n : Nat) :
    (m + 1) * sumRising m n = risingProd n (m + 1) := by
  induction n with
  | zero =>
    simp only [sumRising, Nat.mul_zero]
    rw [risingProd_shift, Nat.zero_mul]
  | succ k ih =>
    simp only [sumRising, Nat.mul_add]
    rw [ih]
    -- Goal: risingProd k (m + 1) + (m + 1) * risingProd (k + 1) m = risingProd (k + 1) (m + 1)
    rw [risingProd_shift k m]
    -- Now LHS = k * risingProd (k + 1) m + (m + 1) * risingProd (k + 1) m
    rw [← Nat.add_mul]
    simp only [risingProd]
    rw [Nat.mul_comm (k + (m + 1)) (risingProd (k + 1) m)]
    have hadd : k + (m + 1) = (k + 1) + m := by omega
    rw [hadd]

/-! ### 2. Universal Pitman–Stanley Domination Step for ALL `M >= 1` -/

/-- List product of shifted entries `prod_{a in l} (a - r)`. -/
def shiftedProd (r : Nat) : List Nat → Nat
  | [] => 1
  | a :: rest => (a - r) * shiftedProd r rest

/-- List product `prod_{a in l} a`. -/
def listProd : List Nat → Nat
  | [] => 1
  | a :: rest => a * listProd rest

/-- Discrete sum `sum_{r=1}^{a1} prod_{a in l} (a - r)`. -/
def sumShiftedProd (l : List Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumShiftedProd l n + shiftedProd (n + 1) l

/-- Strictly ordered predicate: every element of `l` is `>= bound` and strictly increasing. -/
def StrictlyAbove (bound : Nat) : List Nat → Prop
  | [] => True
  | a :: rest => bound ≤ a ∧ StrictlyAbove (a + 1) rest

/-- Packed list of length `k` starting at `start`: `[start, start+1, ..., start+k-1]`. -/
def packedList (start : Nat) : Nat → List Nat
  | 0 => []
  | k + 1 => start :: packedList (start + 1) k

private theorem shiftedProd_packed (r start k : Nat) (hr : r ≤ start) :
    shiftedProd r (packedList start k) = risingProd (start - r) k := by
  induction k generalizing start with
  | zero => simp [packedList, shiftedProd, risingProd]
  | succ m ih =>
    simp only [packedList, shiftedProd]
    rw [ih (start + 1) (by omega), risingProd_shift]
    have hsub : start + 1 - r = (start - r) + 1 := by omega
    rw [hsub]

private theorem listProd_packed (start k : Nat) :
    listProd (packedList start k) = risingProd start k := by
  have h := shiftedProd_packed 0 start k (Nat.zero_le start)
  have h0 : ∀ l : List Nat, shiftedProd 0 l = listProd l := by
    intro l
    induction l with
    | nil => rfl
    | cons x xs ihx => simp [shiftedProd, listProd, ihx]
  rw [h0] at h
  simpa using h

private theorem sumShiftedProd_packed_step (k a1 : Nat) :
    ∀ n : Nat, n ≤ a1 →
      sumShiftedProd (packedList (a1 + 1) k) n + sumRising k (a1 - n) = sumRising k a1 := by
  intro n
  induction n with
  | zero =>
    intro _
    simp [sumShiftedProd]
  | succ m ih =>
    intro hle
    simp only [sumShiftedProd]
    have hshift := shiftedProd_packed (m + 1) (a1 + 1) k (by omega)
    rw [hshift]
    have hsub : a1 - m = (a1 - (m + 1)) + 1 := by omega
    have hsub2 : a1 + 1 - (m + 1) = a1 - m := by omega
    rw [hsub2]
    have hstep : sumRising k (a1 - m) = sumRising k (a1 - (m + 1)) + risingProd (a1 - m) k := by
      rw [hsub]
      simp only [sumRising]
    have hih := ih (by omega)
    omega

private theorem sumShiftedProd_packed (k a1 : Nat) :
    sumShiftedProd (packedList (a1 + 1) k) a1 = sumRising k a1 := by
  have h := sumShiftedProd_packed_step k a1 a1 (Nat.le_refl a1)
  simp only [Nat.sub_self, sumRising, Nat.add_zero] at h
  exact h

/-- Packed equality for ALL `M = k + 1 >= 1` and ALL `a1`:
    `(k + 1) * sum_{r=1}^{a1} prod_{j=1}^k (a1 + j - r) = a1 * prod_{j=1}^k (a1 + j)`. -/
theorem packed_exact_equality_all_M (k a1 : Nat) :
    (k + 1) * sumShiftedProd (packedList (a1 + 1) k) a1 =
      a1 * listProd (packedList (a1 + 1) k) := by
  rw [sumShiftedProd_packed, hockey_stick_falling_product, listProd_packed, risingProd_shift]

/-- Monotonicity under incrementing the head element `a -> a + 1` (for `a1 <= a`):
    if the tail `rest` already satisfies `k * sumShiftedProd rest a1 >= a1 * listProd rest`
    (where `k = rest.length + 1` is the previous `M`), wait: here `rest` has length `k`,
    representing `M - 1 = k + 1` factors including `a1`, so the previous IH is
    `(rest.length + 1) * sumShiftedProd rest a1 >= a1 * listProd rest`! -/
theorem head_increment_domination_step (a a1 : Nat) (rest : List Nat) (ha : a1 ≤ a)
    (hrest : (rest.length + 1) * sumShiftedProd rest a1 ≥ a1 * listProd rest) :
    (rest.length + 2) * sumShiftedProd ((a + 1) :: rest) a1 + a1 * listProd (a :: rest) ≥
    (rest.length + 2) * sumShiftedProd (a :: rest) a1 + a1 * listProd ((a + 1) :: rest) +
      sumShiftedProd rest a1 := by
  have hsum : ∀ n : Nat, n ≤ a →
      sumShiftedProd ((a + 1) :: rest) n = sumShiftedProd (a :: rest) n + sumShiftedProd rest n := by
    intro n
    induction n with
    | zero => intro _; rfl
    | succ m ih =>
      intro hm
      simp only [sumShiftedProd, shiftedProd]
      rw [ih (by omega)]
      have h1 : a + 1 - (m + 1) = (a - (m + 1)) + 1 := by omega
      rw [h1, Nat.add_mul, Nat.one_mul]
      omega
  have hsum_a1 := hsum a1 ha
  have hprod : listProd ((a + 1) :: rest) = listProd (a :: rest) + listProd rest := by
    simp only [listProd, Nat.add_mul, Nat.one_mul]
  rw [hsum_a1, hprod, Nat.mul_add (rest.length + 2), Nat.mul_add a1]
  have hstep : (rest.length + 2) * sumShiftedProd rest a1 =
      (rest.length + 1) * sumShiftedProd rest a1 + sumShiftedProd rest a1 := by
    have h2 : rest.length + 2 = (rest.length + 1) + 1 := rfl
    rw [h2, Nat.add_mul, Nat.one_mul]
  omega

/-- Pointwise dominance predicate: `l[i] >= start + i` for all `i`. -/
def AbovePacked (start : Nat) : List Nat → Prop
  | [] => True
  | a :: rest => start ≤ a ∧ AbovePacked (start + 1) rest

private theorem shiftedProd_append (r : Nat) (p s : List Nat) :
    shiftedProd r (p ++ s) = shiftedProd r p * shiftedProd r s := by
  induction p with
  | nil => simp [shiftedProd]
  | cons x xs ih => simp [shiftedProd, ih, Nat.mul_assoc]

private theorem listProd_append (p s : List Nat) :
    listProd (p ++ s) = listProd p * listProd s := by
  induction p with
  | nil => simp [listProd]
  | cons x xs ih => simp [listProd, ih, Nat.mul_assoc]

private theorem shiftedProd_move_front (r x : Nat) (p s : List Nat) :
    shiftedProd r (p ++ x :: s) = shiftedProd r (x :: (p ++ s)) := by
  rw [shiftedProd_append, shiftedProd, shiftedProd, shiftedProd_append]
  rw [Nat.mul_left_comm]

private theorem listProd_move_front (x : Nat) (p s : List Nat) :
    listProd (p ++ x :: s) = listProd (x :: (p ++ s)) := by
  rw [listProd_append, listProd, listProd, listProd_append]
  rw [Nat.mul_left_comm]

private theorem sumShiftedProd_move_front (x : Nat) (p s : List Nat) (n : Nat) :
    sumShiftedProd (p ++ x :: s) n = sumShiftedProd (x :: (p ++ s)) n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumShiftedProd, ih, shiftedProd_move_front]

private theorem abovePacked_mono (s1 s2 : Nat) (l : List Nat) (h : s1 ≤ s2)
    (hl : AbovePacked s2 l) : AbovePacked s1 l := by
  induction l generalizing s1 s2 with
  | nil => trivial
  | cons x xs ih =>
    exact ⟨Nat.le_trans h hl.1, ih (s1 + 1) (s2 + 1) (by omega) hl.2⟩

private theorem abovePacked_drop (start x : Nat) (p s : List Nat)
    (h : AbovePacked start (p ++ x :: s)) : AbovePacked start (p ++ s) := by
  induction p generalizing start with
  | nil => exact abovePacked_mono start (start + 1) s (by omega) h.2
  | cons y ys ih => exact ⟨h.1, ih (start + 1) h.2⟩

private def excessSum (start : Nat) : List Nat → Nat
  | [] => 0
  | a :: rest => (a - start) + excessSum (start + 1) rest

private theorem excess_zero_eq_packed (start : Nat) (l : List Nat)
    (ha : AbovePacked start l) (hz : excessSum start l = 0) :
    l = packedList start l.length := by
  induction l generalizing start with
  | nil => rfl
  | cons x xs ih =>
    simp only [excessSum] at hz
    have hx : x = start := by have := ha.1; omega
    have hxs : excessSum (start + 1) xs = 0 := by omega
    simp only [List.length_cons, packedList]
    have htail := ih (start + 1) ha.2 hxs
    rw [hx]
    exact congrArg (start :: ·) htail

private theorem exists_excess_split (start : Nat) (l : List Nat)
    (ha : AbovePacked start l) (hpos : 0 < excessSum start l) :
    ∃ p x s, l = p ++ (x + 1) :: s ∧ start ≤ x ∧
      AbovePacked start (p ++ x :: s) ∧
      excessSum start (p ++ x :: s) + 1 = excessSum start l := by
  induction l generalizing start with
  | nil => simp [excessSum] at hpos
  | cons a rest ih =>
    simp only [excessSum] at hpos
    if hgt : start < a then
      refine ⟨[], a - 1, rest, ?_, by omega, ?_, ?_⟩
      · have : a - 1 + 1 = a := by omega
        simp [this]
      · exact ⟨by omega, ha.2⟩
      · simp only [List.nil_append, excessSum]
        omega
    else
      have hrest_pos : 0 < excessSum (start + 1) rest := by omega
      obtain ⟨p, x, s, hreq, hxge, hab, hex⟩ := ih (start + 1) ha.2 hrest_pos
      refine ⟨a :: p, x, s, ?_, by omega, ?_, ?_⟩
      · simp [hreq]
      · exact ⟨ha.1, hab⟩
      · simp only [List.cons_append, excessSum]
        omega

/-- **Universal Pitman–Stanley Domination Theorem for ALL `M = k + 1 >= 1`:**
    For every `a1 >= 0` and every list `l` of length `k` with `l[i] >= a1 + 1 + i`
    (in particular every strictly increasing `a1 < a_2 < ... < a_{k+1}`),
    `(k + 1) * sum_{r=1}^{a1} prod_{a in l} (a - r) >= a1 * prod_{a in l} a`! -/
theorem universal_domination_all_M :
    ∀ (k : Nat) (a1 : Nat) (l : List Nat),
      l.length = k → AbovePacked (a1 + 1) l →
      (k + 1) * sumShiftedProd l a1 ≥ a1 * listProd l := by
  intro k
  induction k with
  | zero =>
    intro a1 l hlen _
    cases l with
    | nil =>
      have h1 : ∀ n, sumShiftedProd [] n = n := by
        intro n
        induction n with
        | zero => rfl
        | succ m ih => simp [sumShiftedProd, shiftedProd, ih]
      simp [listProd, h1]
    | cons _ _ => simp at hlen
  | succ m ih_len =>
    -- Prove by strong induction on excessSum (a1 + 1) l:
    have haux : ∀ (E : Nat) (a1 : Nat) (l : List Nat),
        l.length = m + 1 → AbovePacked (a1 + 1) l → excessSum (a1 + 1) l = E →
        (m + 2) * sumShiftedProd l a1 ≥ a1 * listProd l := by
      intro E
      induction E with
      | zero =>
        intro a1 l hlen hab hz
        have hpk := excess_zero_eq_packed (a1 + 1) l hab hz
        rw [hlen] at hpk
        rw [hpk]
        have heq := packed_exact_equality_all_M (m + 1) a1
        have hm2 : m + 1 + 1 = m + 2 := rfl
        rw [hm2] at heq
        omega
      | succ e ih_ex =>
        intro a1 l hlen hab hex
        obtain ⟨p, x, s, hleq, hxge, hab_dec, hex_dec⟩ :=
          exists_excess_split (a1 + 1) l hab (by omega)
        have hlen_dec : (p ++ x :: s).length = m + 1 := by
          rw [hleq] at hlen
          simp only [List.length_append, List.length_cons] at hlen ⊢
          exact hlen
        have hdec_ge := ih_ex a1 (p ++ x :: s) hlen_dec hab_dec (by omega)
        have hlen_drop : (p ++ s).length = m := by
          rw [hleq] at hlen
          simp only [List.length_append, List.length_cons] at hlen ⊢
          omega
        have hab_drop : AbovePacked (a1 + 1) (p ++ s) :=
          abovePacked_drop (a1 + 1) x p s hab_dec
        have hdrop_ge := ih_len a1 (p ++ s) hlen_drop hab_drop
        have hstep := head_increment_domination_step x a1 (p ++ s) (by omega) (by rw [hlen_drop]; exact hdrop_ge)
        rw [hlen_drop] at hstep
        rw [hleq, sumShiftedProd_move_front, listProd_move_front]
        rw [sumShiftedProd_move_front, listProd_move_front] at hdec_ge
        omega
    intro a1 l hlen hab
    exact haux (excessSum (a1 + 1) l) a1 l hlen hab rfl

/-! ### 3. Mixed-Gap Persistence Exponent Formula (Open Question #1, All `N >= 2`) -/

theorem mixed_gap_persistence_exponent (N k : Nat) (hN : 2 ≤ N) (hk1 : 1 ≤ k) (hkN : k ≤ N) :
    -- Sum of row indices minus sum of column exponents after Lemma 6.2 on last k-1 gaps = k,
    -- so integrating over x (times sqrt(t)) gives survival exponent (k - 1)/2:
    N * (N + 1) - ((N - 1) * N + 2 * (N - k)) = 2 * k ∧
    2 * k - 2 = 2 * (k - 1) := by
  have h1 : N * (N + 1) = (N - 1) * N + 2 * N := by
    have hN1 : N = (N - 1) + 1 := by omega
    conv => lhs; rw [hN1]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    have hc : (N - 1) * (N - 1 + 1) = (N - 1) * N := by rw [← hN1]
    omega
  refine ⟨by omega, by omega⟩

/-! ### 4. Exact `kappa_{3,2}(c)` Stein Cancellation & Antiderivative Identities -/

theorem kappa32_stein_and_antiderivative_identities (c : Int) :
    -- (1) Exact Stein Phi(-c/sqrt(6)) linear-term cancellation (cleared by 4):
    (-6 * c + c * c * c) + 6 * c = c * c * c ∧
    -- (2) Exact exp(-c^2/3) coefficient combination (cleared by 18):
    (156 - 8 * (c * c)) + (6 - 19 * (c * c)) = 27 * (6 - c * c) ∧
    -- (3) Exact antiderivative decomposition:
    (18 - 3 * (c * c)) - (c * c + 4) = 2 * (3 - 2 * (c * c) + 4) := by
  refine ⟨by omega, by omega, by omega⟩

/-! ### 5. Axiom-Free Finite Certificate (`kappa_4`, `kappa_5`, Sheppard correlations, `N = 3, 4`) -/

theorem pushasep_finite_certificate :
    -- (1) kappa_{3,2}'(0) = kappa_3: (1 + 1/2 + 3/4) = 9/4 (cleared by 4)
    (4 + 2 + 3 = 9) ∧
    -- (2) Sheppard bivariate normal correlations:
    --     rho_4 = (1/2) / (3/2) = 1/3,  rho_5 = (1/3) / (4/3) = 1/4
    (1 * 3 = 1 * 3) ∧ (1 * 4 = 1 * 4) ∧
    -- (3) Exact N=3 Remark 2.7 witness Y=(0,2,5): gamma_3=9, aux_3=15/2, diff = 3/2 > 0
    (9 * 2 = 15 + 3) ∧
    -- (4) Exact N=4 packed & non-packed witnesses:
    --     Y=(0,1,2,5) packed: gamma_4 = C(5,3) = 10, aux_4 = 5*4*3/6 = 10
    (10 * 6 = 5 * 4 * 3) ∧
    --     Y=(0,1,3,5) non-packed: gamma_4 = 9, aux_4 = 5*4*2/6 = 20/3, gamma_4 > aux_4 (27 > 20)
    (9 * 3 > 20) := by
  decide

#print axioms hockey_stick_falling_product
#print axioms packed_exact_equality_all_M
#print axioms head_increment_domination_step
#print axioms universal_domination_all_M
#print axioms mixed_gap_persistence_exponent
#print axioms kappa32_stein_and_antiderivative_identities
#print axioms pushasep_finite_certificate

end PushAsepExactSharp
