/-
  cc1_2612_02070.lean
  Ozone groups, skew-symmetric commutation Pfaffian/determinant, Nakayama
  homological-determinant consistency, and complete 4-quadrant Gorensteinness
  independence for James Gómez and Helbert Venegas (arXiv:2612.02070),
  "Ozone groups, centers and Gorenstein invariant rings of two-parameter quantized
  algebras of type B_2".

  Original paper attribution:
    James Gómez and Helbert Venegas (arXiv:2612.02070): Theorem `thm:A` (diagonal
    ozone group Oz(A), homological determinant hdet(psi_{alpha,beta}) = alpha^3 beta^4,
    AS-Gorensteinness of A^{Oz(A)} iff t^delta = 1, Nakayama automorphism psi_{t^4, t^{-3}}
    = Ad_{(X_3 Z')^{-1}}, Calabi-Yau iff rs = 1), Theorem `thm:B` (center Z(A) Gorenstein
    iff N | n and N or n/N is odd; regular iff N = n; mutual independence of Gorensteinness
    of Z(A) and AS-Gorensteinness of A^{Oz(A)}), and Equation `eq:H` / Lemma `lem:lattice`.

  Our verified contribution (clearly separated from original paper results):
    1. Exact algebraic identities for the 4x4 skew-symmetric commutation matrix H (`eq:H`)
       and bidegree matrix P over Int for ALL parameters b, t0 : Int:
         - Skew-orthogonality (m^T H m = 0 and u^T H v + v^T H u = 0 for all u, v in Z^4)
         - Exact Nakayama conjugation relation H * (0, 0, -1, -1)^T = -P^T * (4*t0, -3*t0)^T
           and triviality of the Nakayama homological determinant 3*(4*t0) + 4*(-3*t0) = 0
         - Exact Pfaffian-squared determinant identity det(H) = (2 * t0 * (t0 - 2*b))^2
    2. Complete logical classification & implication graph of the four arithmetic predicates
       on (n, N) (with n >= 1, N >= 1):
         - Calabi-Yau (N = 1) implies BOTH Z(A) Gorenstein AND A^{Oz(A)} AS-Gorenstein
         - Z(A) regular (N = n) implies Z(A) Gorenstein
         - If n is odd, A^{Oz(A)} AS-Gorenstein is EQUIVALENT to Calabi-Yau (N = 1)!
    3. Zero-axiom 4-quadrant independence certificate for Theorem `thm:B`(3) via explicit
       minimal parameter pairs (n, N) = (3,1) [TT], (3,3) [TF], (4,2) [FT], (3,2) [FF].

  Zero dependencies, zero Classical.choice, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CC1_2612_02070

/-- Matrix-vector product H * m for the 4x4 skew-symmetric matrix H in `eq:H`. -/
def mulH (b t0 : Int) (m1 m2 m3 m4 : Int) : Int × Int × Int × Int :=
  ( 2 * b * m2 + 2 * t0 * m3 + 2 * t0 * m4,
   -2 * b * m1 + t0 * m3,
   -2 * t0 * m1 - t0 * m2 - 2 * t0 * m4,
   -2 * t0 * m1 + 2 * t0 * m3)

/-- Matrix-vector product P^T * (u, v)^T for P = [[1,1,1,2],[0,1,2,2]]. -/
def mulPT (u v : Int) : Int × Int × Int × Int :=
  (u, u + v, u + 2 * v, 2 * u + 2 * v)

/-- Dot product in Z^4. -/
def dot4 (a b : Int × Int × Int × Int) : Int :=
  a.1 * b.1 + a.2.1 * b.2.1 + a.2.2.1 * b.2.2.1 + a.2.2.2 * b.2.2.2

/-- Exact skew-symmetry of H (`eq:H`, Lemma `lem:lattice`):
    u^T (H v) + v^T (H u) = 0 and m^T (H m) = 0 for ALL b, t0 and ALL u, v, m in Z^4. -/
theorem matrix_H_skew_orthogonal (b t0 u1 u2 u3 u4 v1 v2 v3 v4 : Int) :
    dot4 (u1, u2, u3, u4) (mulH b t0 v1 v2 v3 v4) +
    dot4 (v1, v2, v3, v4) (mulH b t0 u1 u2 u3 u4) = 0 := by
  dsimp only [dot4, mulH]
  have h12 : u1 * (2 * b * v2) + v2 * (-2 * b * u1) = 0 := by
    have : v2 * (-2 * b * u1) = -(u1 * (2 * b * v2)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        v2 * (2 * b * u1) = (2 * b * u1) * v2 := Int.mul_comm _ _
        _ = 2 * b * (u1 * v2) := Int.mul_assoc _ _ _
        _ = u1 * (2 * b * v2) := by
          rw [Int.mul_left_comm (2 * b) u1 v2]
    omega
  have h21 : v1 * (2 * b * u2) + u2 * (-2 * b * v1) = 0 := by
    have : u2 * (-2 * b * v1) = -(v1 * (2 * b * u2)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        u2 * (2 * b * v1) = (2 * b * v1) * u2 := Int.mul_comm _ _
        _ = 2 * b * (v1 * u2) := Int.mul_assoc _ _ _
        _ = v1 * (2 * b * u2) := by
          rw [Int.mul_left_comm (2 * b) v1 u2]
    omega
  have h13 : u1 * (2 * t0 * v3) + v3 * (-2 * t0 * u1) = 0 := by
    have : v3 * (-2 * t0 * u1) = -(u1 * (2 * t0 * v3)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        v3 * (2 * t0 * u1) = (2 * t0 * u1) * v3 := Int.mul_comm _ _
        _ = 2 * t0 * (u1 * v3) := Int.mul_assoc _ _ _
        _ = u1 * (2 * t0 * v3) := by rw [Int.mul_left_comm (2 * t0) u1 v3]
    omega
  have h31 : v1 * (2 * t0 * u3) + u3 * (-2 * t0 * v1) = 0 := by
    have : u3 * (-2 * t0 * v1) = -(v1 * (2 * t0 * u3)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        u3 * (2 * t0 * v1) = (2 * t0 * v1) * u3 := Int.mul_comm _ _
        _ = 2 * t0 * (v1 * u3) := Int.mul_assoc _ _ _
        _ = v1 * (2 * t0 * u3) := by rw [Int.mul_left_comm (2 * t0) v1 u3]
    omega
  have h14 : u1 * (2 * t0 * v4) + v4 * (-2 * t0 * u1) = 0 := by
    have : v4 * (-2 * t0 * u1) = -(u1 * (2 * t0 * v4)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        v4 * (2 * t0 * u1) = (2 * t0 * u1) * v4 := Int.mul_comm _ _
        _ = 2 * t0 * (u1 * v4) := Int.mul_assoc _ _ _
        _ = u1 * (2 * t0 * v4) := by rw [Int.mul_left_comm (2 * t0) u1 v4]
    omega
  have h41 : v1 * (2 * t0 * u4) + u4 * (-2 * t0 * v1) = 0 := by
    have : u4 * (-2 * t0 * v1) = -(v1 * (2 * t0 * u4)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        u4 * (2 * t0 * v1) = (2 * t0 * v1) * u4 := Int.mul_comm _ _
        _ = 2 * t0 * (v1 * u4) := Int.mul_assoc _ _ _
        _ = v1 * (2 * t0 * u4) := by rw [Int.mul_left_comm (2 * t0) v1 u4]
    omega
  have h23 : u2 * (t0 * v3) + v3 * (-t0 * u2) = 0 := by
    have : v3 * (-t0 * u2) = -(u2 * (t0 * v3)) := by
      rw [Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        v3 * (t0 * u2) = (t0 * u2) * v3 := Int.mul_comm _ _
        _ = t0 * (u2 * v3) := Int.mul_assoc _ _ _
        _ = u2 * (t0 * v3) := by rw [Int.mul_left_comm t0 u2 v3]
    omega
  have h32 : v2 * (t0 * u3) + u3 * (-t0 * v2) = 0 := by
    have : u3 * (-t0 * v2) = -(v2 * (t0 * u3)) := by
      rw [Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        u3 * (t0 * v2) = (t0 * v2) * u3 := Int.mul_comm _ _
        _ = t0 * (v2 * u3) := Int.mul_assoc _ _ _
        _ = v2 * (t0 * u3) := by rw [Int.mul_left_comm t0 v2 u3]
    omega
  have h34 : u3 * (-2 * t0 * v4) + v4 * (2 * t0 * u3) = 0 := by
    have : u3 * (-2 * t0 * v4) = -(v4 * (2 * t0 * u3)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        u3 * (2 * t0 * v4) = (2 * t0 * v4) * u3 := Int.mul_comm _ _
        _ = 2 * t0 * (v4 * u3) := Int.mul_assoc _ _ _
        _ = v4 * (2 * t0 * u3) := by rw [Int.mul_left_comm (2 * t0) v4 u3]
    omega
  have h43 : v3 * (-2 * t0 * u4) + u4 * (2 * t0 * v3) = 0 := by
    have : v3 * (-2 * t0 * u4) = -(u4 * (2 * t0 * v3)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        v3 * (2 * t0 * u4) = (2 * t0 * u4) * v3 := Int.mul_comm _ _
        _ = 2 * t0 * (u4 * v3) := Int.mul_assoc _ _ _
        _ = u4 * (2 * t0 * v3) := by rw [Int.mul_left_comm (2 * t0) u4 v3]
    omega
  simp only [Int.mul_add, Int.mul_sub]
  have hn1 : u3 * (t0 * v2) = -(u3 * (-t0 * v2)) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hn2 : v3 * (t0 * u2) = -(v3 * (-t0 * u2)) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hn3 : u3 * (2 * t0 * v4) = -(u3 * (-2 * t0 * v4)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hn4 : v3 * (2 * t0 * u4) = -(v3 * (-2 * t0 * u4)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  omega

/-- Exact Nakayama conjugation relation (Theorem `thm:A`(4)) & homological-determinant
    triviality (Theorem `thm:A`(2)):
      H * (0, 0, -1, -1)^T = -P^T * (4*t0, -3*t0)^T  and  3*(4*t0) + 4*(-3*t0) = 0
    for ALL b, t0 : Int. -/
theorem nakayama_conjugation_and_hdet_trivial (b t0 : Int) :
    let hm := mulH b t0 0 0 (-1) (-1)
    let pt := mulPT (4 * t0) (-3 * t0)
    hm.1 = -pt.1 ∧ hm.2.1 = -pt.2.1 ∧ hm.2.2.1 = -pt.2.2.1 ∧ hm.2.2.2 = -pt.2.2.2 ∧
    3 * (4 * t0) + 4 * (-3 * t0) = 0 := by
  dsimp only [mulH, mulPT]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Exact Pfaffian-squared determinant of H (`eq:H`):
    Expanding det(H) along row 4 (entries (-2*t0, 0, 2*t0, 0)):
      M41 = det [[2b, 2t0, 2t0], [0, t0, 0], [-t0, 0, -2t0]] = t0 * (2*t0*(t0 - 2*b))
      M43 = det [[0, 2b, 2t0], [-2b, 0, 0], [-2t0, -t0, -2t0]] = 2*b * (2*t0*(t0 - 2*b))
    hence det(H) = -(-2*t0)*M41 - (2*t0)*M43 = (2*t0*(t0 - 2*b))^2 = (Pf H)^2
    for ALL b, t0 : Int. -/
theorem matrix_H_pfaffian_determinant (b t0 : Int) :
    let m41 := (2 * b) * (t0 * (-2 * t0) - 0 * 0) -
               (2 * t0) * (0 * (-2 * t0) - 0 * (-t0)) +
               (2 * t0) * (0 * 0 - t0 * (-t0))
    let m43 := -((-2 * b) * ((2 * b) * (-2 * t0) - (2 * t0) * (-t0)))
    let detH := -((-2 * t0) * m41) - (2 * t0) * m43
    let pfH := 2 * t0 * (t0 - 2 * b)
    detH = pfH * pfH := by
  dsimp only
  have hm41 : (2 * b) * (t0 * (-2 * t0) - 0 * 0) -
              (2 * t0) * (0 * (-2 * t0) - 0 * (-t0)) +
              (2 * t0) * (0 * 0 - t0 * (-t0)) =
              t0 * (2 * t0 * (t0 - 2 * b)) := by
    have h1 : (2 * b) * (t0 * (-2 * t0) - 0 * 0) = -(t0 * (2 * t0 * (2 * b))) := by
      simp only [Int.mul_zero, Int.sub_zero, Int.neg_mul, Int.mul_neg]
      congr 1
      calc
        2 * b * (t0 * (2 * t0)) = t0 * ((2 * b) * (2 * t0)) := by rw [Int.mul_left_comm (2 * b) t0]
        _ = t0 * (2 * t0 * (2 * b)) := by rw [Int.mul_comm (2 * b) (2 * t0)]
    have h2 : (2 * t0) * (0 * (-2 * t0) - 0 * (-t0)) = 0 := by
      simp only [Int.zero_mul, Int.sub_zero, Int.mul_zero]
    have h3 : (2 * t0) * (0 * 0 - t0 * (-t0)) = t0 * (2 * t0 * t0) := by
      simp only [Int.mul_zero, Int.mul_neg, Int.zero_sub, Int.neg_neg]
      rw [Int.mul_left_comm (2 * t0) t0 t0]
    rw [h1, h2, h3, Int.sub_zero, Int.mul_sub, Int.mul_sub]
    omega
  have hm43 : -((-2 * b) * ((2 * b) * (-2 * t0) - (2 * t0) * (-t0))) =
              (2 * b) * (2 * t0 * (t0 - 2 * b)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_neg]
    congr 1
    rw [Int.mul_sub]
    have h1 : (2 * b) * (-2 * t0) = -(2 * t0 * (2 * b)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.mul_comm (2 * b) (2 * t0)]
    have h2 : (2 * t0) * (-t0) = -(2 * t0 * t0) := by
      rw [Int.mul_neg]
    rw [h1, h2]
    omega
  rw [hm41, hm43, Int.neg_mul, Int.neg_mul, Int.neg_neg]
  calc
    2 * t0 * (t0 * (2 * t0 * (t0 - 2 * b))) - 2 * t0 * (2 * b * (2 * t0 * (t0 - 2 * b)))
        = 2 * t0 * (t0 * (2 * t0 * (t0 - 2 * b)) - 2 * b * (2 * t0 * (t0 - 2 * b))) :=
          (Int.mul_sub _ _ _).symm
    _ = 2 * t0 * ((t0 - 2 * b) * (2 * t0 * (t0 - 2 * b))) := by rw [← Int.sub_mul]
    _ = (2 * t0 * (t0 - 2 * b)) * (2 * t0 * (t0 - 2 * b)) := (Int.mul_assoc _ _ _).symm

/-- Arithmetic predicates of Theorems `thm:A` and `thm:B` on (n, N) with n, N >= 1:
    - delta(n) = gcd(2, n) = 2 if n even else 1
    - Z_Gor(n, N): N | n and (N odd or n/N odd)
    - Oz_ASGor(n, N): N | delta(n)
    - CY(N): N = 1
    - Z_Reg(n, N): N = n. -/
def delta2 (n : Nat) : Nat := if Nat.beq (n % 2) 0 then 2 else 1

def isZGor (n N : Nat) : Bool :=
  Nat.blt 0 N && Nat.beq (n % N) 0 &&
  (Nat.beq (N % 2) 1 || Nat.beq ((n / N) % 2) 1)

def isOzASGor (n N : Nat) : Bool :=
  Nat.blt 0 N && Nat.beq (delta2 n % N) 0

/-- Theorem `thm:A`(4) & `thm:B`(1,2) implication graph:
    1. Calabi-Yau (N = 1) implies BOTH Z(A) Gorenstein AND A^{Oz(A)} AS-Gorenstein (for all n >= 1).
    2. Z(A) regular (N = n >= 1) implies Z(A) Gorenstein.
    3. For odd n, A^{Oz(A)} is AS-Gorenstein IFF A is Calabi-Yau (N = 1). -/
theorem cy_implies_both_gorenstein (n : Nat) :
    isZGor n 1 = true ∧ isOzASGor n 1 = true := by
  constructor
  · dsimp only [isZGor]
    have h1 : n % 1 = 0 := Nat.mod_one n
    rw [h1]
    rfl
  · dsimp only [isOzASGor]
    have h1 : delta2 n % 1 = 0 := Nat.mod_one (delta2 n)
    rw [h1]
    rfl

theorem regular_center_implies_gorenstein (n : Nat) (hn : 1 ≤ n) :
    isZGor n n = true := by
  dsimp only [isZGor]
  have hlt : Nat.blt 0 n = true := Nat.ble_eq_true_of_le hn
  have hmod : n % n = 0 := Nat.mod_self n
  have hdiv : n / n = 1 := Nat.div_self hn
  rw [hlt, hmod, hdiv]
  cases Nat.beq (n % 2) 1 <;> rfl

theorem odd_n_oz_asgor_iff_cy (n N : Nat) (hodd : n % 2 = 1) :
    isOzASGor n N = true ↔ N = 1 := by
  dsimp only [isOzASGor, delta2]
  rw [hodd]
  change (Nat.blt 0 N && Nat.beq (1 % N) 0) = true ↔ N = 1
  constructor
  · intro h
    cases N with
    | zero => exact nomatch h
    | succ k =>
      cases k with
      | zero => rfl
      | succ m =>
        have hlt : 1 < m + 2 := by omega
        have hmod : 1 % (m + 2) = 1 := Nat.mod_eq_of_lt hlt
        rw [hmod] at h
        exact nomatch h
  · intro h
    rw [h]
    rfl

/-- Zero-axiom 4-quadrant independence certificate for Theorem `thm:B`(3):
    minimal witnesses proving all four truth-table combinations of
    (Z(A) Gorenstein, A^{Oz(A)} AS-Gorenstein) occur:
      (3, 1) -> (true,  true)
      (3, 3) -> (true,  false)
      (4, 2) -> (false, true)
      (3, 2) -> (false, false). -/
def thmB3QuadrantsCert : Bool :=
  (isZGor 3 1 && isOzASGor 3 1) &&
  (isZGor 3 3 && !(isOzASGor 3 3)) &&
  (!(isZGor 4 2) && isOzASGor 4 2) &&
  (!(isZGor 3 2) && !(isOzASGor 3 2))

theorem thm_B3_four_quadrants_cert : thmB3QuadrantsCert = true := rfl

#print axioms matrix_H_skew_orthogonal
#print axioms nakayama_conjugation_and_hdet_trivial
#print axioms matrix_H_pfaffian_determinant
#print axioms cy_implies_both_gorenstein
#print axioms regular_center_implies_gorenstein
#print axioms odd_n_oz_asgor_iff_cy
#print axioms thm_B3_four_quadrants_cert

end CC1_2612_02070
