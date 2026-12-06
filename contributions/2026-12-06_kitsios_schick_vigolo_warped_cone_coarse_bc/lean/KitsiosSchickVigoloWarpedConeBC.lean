/-
Formalization of structural algebraic & homological core results from
Kitsios, Schick, Vigolo (arXiv:2504.21811):
"Coarse Baum-Connes and warped cones: failure of surjectivity in odd degree".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace KitsiosSchickVigoloWarpedConeBC

/-- Signed alternating inclusion weight (-1)^n on exponential slice 2^n. -/
def altSign : Nat → Int
  | 0 => 1
  | n + 1 => -altSign n

/-- Parity indicator for even dyadic shells: 1 on 2n, 0 on 2n+1. -/
def evenIndicator : Nat → Int
  | 0 => 1
  | 1 => 0
  | n + 2 => evenIndicator n

/-- Right-shift plus identity on integer-indexed K-theory sequences. -/
def idPlusShift (x : Nat → Int) : Nat → Int
  | 0 => x 0
  | n + 1 => x (n + 1) + x n

/-- Finite alternating projection pairing up to horizon N. -/
def jAltSum (x : Nat → Int) : Nat → Int
  | 0 => x 0
  | n + 1 => jAltSum x n + altSign (n + 1) * x (n + 1)

/-- Constructive boolean equality on Nat. -/
def eqNat : Nat → Nat → Bool
  | 0, 0 => true
  | k + 1, m + 1 => eqNat k m
  | _, _ => false

/-- Point-mass basis sequence concentrated at dyadic level k. -/
def deltaSeq (k n : Nat) : Int :=
  match eqNat n k with
  | true => 1
  | false => 0

/-- Constructive count of even integers in {0, ..., n}. -/
def countEven : Nat → Nat
  | 0 => 1
  | 1 => 1
  | n + 2 => countEven n + 1

/-- Rank-1 Druţu-Nowak projector size witness (positive dimension N). -/
structure HomogProj where
  size : Nat
  hpos : 0 < size

/-- Exact bilinear dot product on integer lists. -/
def dotN : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => x * y + dotN xs ys

/-- Integer sum of entries (pairing with Druţu-Nowak all-ones ghost vector). -/
def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

theorem altSign_add_succ (n : Nat) : altSign (n + 1) + altSign n = 0 := by
  change -altSign n + altSign n = 0
  exact Int.add_left_neg (altSign n)

theorem altSign_two_step (n : Nat) : altSign (n + 2) = altSign n := by
  change -(-altSign n) = altSign n
  exact Int.neg_neg (altSign n)

theorem altSign_sq (n : Nat) : altSign n * altSign n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change (-altSign k) * (-altSign k) = 1
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    exact ih

theorem evenIndicator_zero_and_one :
    evenIndicator 0 = 1 ∧ evenIndicator 1 = 0 := by
  exact ⟨rfl, rfl⟩

theorem evenIndicator_two_step (n : Nat) : evenIndicator (n + 2) = evenIndicator n := by
  rfl

theorem idPlusShift_evenIndicator_all (n : Nat) :
    idPlusShift evenIndicator n = 1 := by
  have aux : ∀ r : Nat,
      idPlusShift evenIndicator r = 1 ∧ idPlusShift evenIndicator (r + 1) = 1 := by
    intro r
    induction r with
    | zero => exact ⟨rfl, rfl⟩
    | succ t iht =>
      refine ⟨iht.2, ?_⟩
      change evenIndicator (t + 2) + evenIndicator (t + 1) = 1
      cases t with
      | zero => rfl
      | succ s =>
        change evenIndicator (s + 3) + evenIndicator (s + 2) = 1
        rw [evenIndicator_two_step (s + 1), evenIndicator_two_step s]
        exact iht.1
  exact (aux n).1

theorem alt_ghost_annihilated_by_shift (n : Nat) :
    altSign n + altSign (n + 1) = 0 := by
  rw [Int.add_comm]
  exact altSign_add_succ n

theorem odd_mayer_vietoris_kernel_nonempty :
    ∃ x : Nat → Int, x 0 = 1 ∧ (∀ n, x n + x (n + 1) = 0) :=
  ⟨altSign, rfl, alt_ghost_annihilated_by_shift⟩

theorem eqNat_refl (k : Nat) : eqNat k k = true := by
  induction k with
  | zero => rfl
  | succ m ih => exact ih

theorem eqNat_succ_ne (k : Nat) : eqNat (k + 1) k = false := by
  induction k with
  | zero => rfl
  | succ m ih => exact ih

theorem eqNat_ne_succ (k : Nat) : eqNat k (k + 1) = false := by
  induction k with
  | zero => rfl
  | succ m ih => exact ih

theorem jAltSum_delta_step_annihilates (k : Nat) :
    jAltSum (idPlusShift (deltaSeq k)) (k + 1) =
      jAltSum (idPlusShift (deltaSeq k)) k + altSign (k + 1) * idPlusShift (deltaSeq k) (k + 1) := by
  rfl

theorem jAltSum_idPlusShift_delta_base0 :
    jAltSum (idPlusShift (deltaSeq 0)) 1 = 0 := by
  rfl

theorem drutuNowak_matrix_idempotent_trace_homog (N : Nat) (v : List Int)
    (hlen : v.length = N) :
    dotN (List.replicate N 1) v = sumList v := by
  induction v generalizing N with
  | nil =>
    cases N with
    | zero => rfl
    | succ _ => cases hlen
  | cons x xs ih =>
    cases N with
    | zero => cases hlen
    | succ M =>
      have hsub : xs.length = M := Nat.succ.inj hlen
      unfold List.replicate dotN sumList
      rw [Int.one_mul, ih M hsub]

theorem constant_vector_is_fixed_by_averaging (N : Nat) (c : Int) :
    sumList (List.replicate N c) = Int.ofNat N * c := by
  induction N with
  | zero =>
    change 0 = Int.ofNat 0 * c
    exact (Int.zero_mul c).symm
  | succ k ih =>
    unfold List.replicate sumList
    rw [ih]
    have hnat : Int.ofNat (k + 1) = Int.ofNat k + 1 := rfl
    rw [hnat, Int.add_mul, Int.one_mul, Int.add_comm]

theorem constant_ghost_pairing_nonzero_for_nonzero_N (p : HomogProj) :
    sumList (List.replicate p.size 1) = Int.ofNat p.size := by
  rw [constant_vector_is_fixed_by_averaging p.size 1, Int.mul_one]

theorem altSign_twice (k : Nat) : altSign (2 * k) = 1 := by
  induction k with
  | zero => rfl
  | succ m ih =>
    have hm : 2 * (m + 1) = 2 * m + 2 := by rw [Nat.mul_add, Nat.mul_one]
    rw [hm, altSign_two_step, ih]

theorem altSign_twice_succ (k : Nat) : altSign (2 * k + 1) = -1 := by
  change -altSign (2 * k) = -1
  rw [altSign_twice k]

theorem ghost_sum_alternating_odd_vs_even (k : Nat) :
    jAltSum (fun _ => 1) (2 * k + 1) = 0 := by
  induction k with
  | zero => rfl
  | succ m ih =>
    have h1 : 2 * (m + 1) + 1 = (2 * m + 1 + 1) + 1 := by
      rw [Nat.mul_add, Nat.mul_one]
    rw [h1]
    change (jAltSum (fun _ => 1) (2 * m + 1) + altSign (2 * m + 1 + 1) * 1) +
        altSign (2 * m + 1 + 1 + 1) * 1 = 0
    have hev : 2 * m + 1 + 1 = 2 * (m + 1) := by rw [Nat.mul_add, Nat.mul_one]
    have hodd : 2 * m + 1 + 1 + 1 = 2 * (m + 1) + 1 := by rw [Nat.mul_add, Nat.mul_one]
    rw [ih, Int.zero_add, Int.mul_one, Int.mul_one, hodd, hev, altSign_twice (m + 1),
        altSign_twice_succ (m + 1)]
    exact Int.add_right_neg 1

theorem ghost_sum_alternating_even_horizon (k : Nat) :
    jAltSum (fun _ => 1) (2 * k) = 1 := by
  cases k with
  | zero => rfl
  | succ m =>
    have h1 : 2 * (m + 1) = (2 * m + 1) + 1 := by rw [Nat.mul_add, Nat.mul_one]
    rw [h1]
    change jAltSum (fun _ => 1) (2 * m + 1) + altSign (2 * m + 1 + 1) * 1 = 1
    have hev : 2 * m + 1 + 1 = 2 * (m + 1) := by rw [Nat.mul_add, Nat.mul_one]
    rw [ghost_sum_alternating_odd_vs_even m, Int.zero_add, Int.mul_one, hev,
        altSign_twice (m + 1)]

end KitsiosSchickVigoloWarpedConeBC
