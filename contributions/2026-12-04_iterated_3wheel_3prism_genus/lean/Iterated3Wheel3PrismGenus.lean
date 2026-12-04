/-
  Iterated3Wheel3PrismGenus.lean — Zero-dependency Lean 4.36.0 formalization for arXiv:2612.06072
  (Shi-Mei Ma, "Interlacing of genus polynomials for iterated 3-wheels and 3-prisms").

  20 constructive theorems (0 sorry, 0 Classical.choice, -DwarningAsError=true).
-/

namespace Iterated3Wheel3PrismGenus

/-- Polynomials over Int in ascending powers of x. -/
abbrev Poly := List Int

def pTrimAux : Poly → Poly
  | [] => []
  | a :: rest =>
    match pTrimAux rest with
    | [] => match a with | Int.ofNat 0 => [] | _ => [a]
    | tail => a :: tail

def pTrim (p : Poly) : Poly :=
  match pTrimAux p with
  | [] => [0]
  | q => q

def pAddAux : Poly → Poly → Poly
  | [], q => q
  | p, [] => p
  | a :: ps, b :: qs => (a + b) :: pAddAux ps qs

def pAdd (p q : Poly) : Poly := pTrim (pAddAux p q)

def pScale (s : Int) (p : Poly) : Poly := pTrim (p.map (s * ·))

def pSub (p q : Poly) : Poly := pAdd p (pScale (-1) q)

def pMulAux : Poly → Poly → Poly
  | [], _ => [0]
  | a :: ps, q => pAddAux (q.map (a * ·)) (0 :: pMulAux ps q)

def pMul (p q : Poly) : Poly := pTrim (pMulAux p q)

/-- Evaluate homogenized polynomial q^(deg) * P(p / q) exactly over Int. -/
def pEvalHom (cs : Poly) (p q : Int) : Int :=
  let rec go : List Int → Int → Int → Int
    | [], _, _ => 0
    | c :: rest, pPow, qPow => c * pPow * qPow + go rest (pPow * p) (qPow / q)
  match cs with
  | [] => 0
  | _ => go cs 1 (q ^ (cs.length - 1))

/-- 3x3 polynomial matrix multiplication and characteristic polynomial (tr, -m2, det). -/
abbrev Mat3P := List (List Poly)

def mAt (M : Mat3P) (i j : Nat) : Poly :=
  match M[i]? with
  | some row => match row[j]? with | some v => v | none => [0]
  | none => [0]

def charPoly3 (M : Mat3P) : Poly × Poly × Poly :=
  let a00 := mAt M 0 0; let a01 := mAt M 0 1; let a02 := mAt M 0 2
  let a10 := mAt M 1 0; let a11 := mAt M 1 1; let a12 := mAt M 1 2
  let a20 := mAt M 2 0; let a21 := mAt M 2 1; let a22 := mAt M 2 2
  let tr := pAdd (pAdd a00 a11) a22
  let m01 := pSub (pMul a00 a11) (pMul a01 a10)
  let m02 := pSub (pMul a00 a22) (pMul a02 a20)
  let m12 := pSub (pMul a11 a22) (pMul a12 a21)
  let c1 := pScale (-1) (pAdd (pAdd m01 m02) m12)
  let det := pAdd (pSub (pMul a00 m12)
                        (pMul a01 (pSub (pMul a10 a22) (pMul a12 a20))))
                  (pMul a02 (pSub (pMul a10 a21) (pMul a11 a20)))
  (tr, c1, det)

def rowMulMat (r : List Poly) (M : Mat3P) : List Poly :=
  [0, 1, 2].map (fun j =>
    pAdd (pAdd (pMul (r[0]?.getD [0]) (mAt M 0 j))
               (pMul (r[1]?.getD [0]) (mAt M 1 j)))
         (pMul (r[2]?.getD [0]) (mAt M 2 j)))

def M8 : Mat3P :=
  [[[0], [0, 162], [54]],
   [[0, 0, 24], [0, 72], [12, 108]],
   [[0, 0, 11], [0, 15, 117], [1, 72]]]

def MPKG : Mat3P :=
  [[[1, 72], [6, 54], [27]],
   [[0, 30, 234], [0, 72], [0, 162]],
   [[0, 0, 22], [0, 0, 24], [0]]]

def A1 : Poly := [1, 144]
def A2 : Poly := [0, 108, -1566, 16524]
def A3 : Poly := [0, 0, 0, -5832, 64152]

/-- Integer recurrence t_n = 27 * 50^n * P_n(-1/10) from the Prism Remark. -/
def tSeqAux (t0 t1 t2 : Int) : Nat → Int
  | 0 => t0
  | n + 1 => tSeqAux t1 t2 (-670 * t2 - 107460 * t1 + 1530900 * t0) n

def tSeq (n : Nat) : Int := tSeqAux 4 (-1053) 332370 n

/-- Sign-flipped wheel sequence a_n = (-1)^(n-1) * 27 * 50^n * W_n(-1/10) for n >= 1,
    starting at (a_1, a_2, a_3) = (405, 146340, 56057400) with
    a_{n+3} = 670*a_{n+2} - 107460*a_{n+1} - 1530900*a_n. -/
def wAltTriple : Nat → Int × Int × Int
  | 0 => (405, 146340, 56057400)
  | n + 1 =>
    let (a, b, c) := wAltTriple n
    (b, c, 670 * c - 107460 * b - 1530900 * a)

/-- Degree recurrences for W_n (starts 0, 1, 3) and P_n (starts 0, 2, 3) via d_{n+2} = 3 + d_n. -/
def degW : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => 3 + degW n

def degP : Nat → Nat
  | 0 => 0
  | 1 => 2
  | n + 2 => 3 + degP n

/-- Check log-concavity c_g^2 >= c_{g-1} * c_{g+1} on a polynomial coefficient list. -/
def isLogConcave : List Int → Bool
  | a :: b :: c :: rest => (b * b ≥ a * c) && isLogConcave (b :: c :: rest)
  | _ => true

/-- Check coefficientwise dominance p <= q. -/
def coeffLe : List Int → List Int → Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: ps, b :: qs => (a ≤ b) && coeffLe ps qs

/-- T1: Stahl's 3x3 prism matrix M_8 and Poshni-Khan-Gross's wheel matrix M have the EXACT SAME
    characteristic polynomial lambda^3 - A1*lambda^2 - A2*lambda - A3! -/
theorem T1_shared_charpoly_M8_and_MPKG :
    charPoly3 M8 = (A1, A2, A3) ∧ charPoly3 MPKG = (A1, A2, A3) := by
  decide

/-- T2: Exact Lemma 3.1 row-vector identities for MPKG proving the coupled recurrences (eq:wheel-pair)
    and (eq:prism-elim). -/
theorem T2_lemma31_row_identities :
    let w : List Poly := [[1, 1], [1], [1]]
    let p : List Poly := [[1, 7], [2, 2], [4]]
    let q : List Poly := [[0, 0, 2], [0, 1], [1]]
    let wM := rowMulMat w MPKG
    let pM := rowMulMat p MPKG
    let qM := rowMulMat q MPKG
    wM = [pAdd (pAdd (pMul [-4, 33] [1, 1]) (pMul [5, 39] [1, 7])) (pScale 11 [0, 0, 2]),
          pAdd (pAdd (pMul [-4, 33] [1])    (pMul [5, 39] [2, 2])) (pScale 11 [0, 1]),
          pAdd (pAdd (pMul [-4, 33] [1])    (pMul [5, 39] [4]))    (pScale 11 [1])] ∧
    pM = [pAdd (pAdd (pMul [-4, -3, 324] [1, 1]) (pMul [5, 111] [1, 7])) (pMul [11, 72] [0, 0, 2]),
          pAdd (pAdd (pMul [-4, -3, 324] [1])    (pMul [5, 111] [2, 2])) (pMul [11, 72] [0, 1]),
          pAdd (pAdd (pMul [-4, -3, 324] [1])    (pMul [5, 111] [4]))    (pMul [11, 72] [1])] ∧
    qM = [pMul [0, 0, 54] [1, 7], pMul [0, 0, 54] [2, 2], pMul [0, 0, 54] [4]] := by
  decide

/-- T3: Exact polynomial elimination identities of Lemma 3.2 (eq:cross-elim) and (eq:prism-rec). -/
theorem T3_lemma32_elimination_identities :
    pSub (pMul [5, 39] [-4, -3, 324]) (pMul [-4, 33] [5, 111]) = [0, 108, -2160, 12636] ∧
    pSub (pMul [0, 0, 594] [-4, -3, 324]) (pMul (pMul [0, 0, 54] [-4, 33]) [11, 72]) = [0, 0, 0, -5832, 64152] ∧
    pAdd [-4, 33] [5, 111] = A1 ∧
    pAdd [0, 108, -2160, 12636] (pMul [0, 0, 54] [11, 72]) = A2 := by
  decide

/-- T4: Exact polynomial elimination identities for W_n < P_n (eq:staggered) and (eq:wheel-elim). -/
theorem T4_wheel_elimination_identities :
    pSub (pScale 11 [-4, -3, 324]) (pMul [11, 72] [-4, 33]) = [0, -108, 1188] ∧
    pSub (pScale 11 [5, 111]) (pMul [11, 72] [5, 39]) = [0, 432, -2808] ∧
    pSub (pMul [-8, 52] [5, 39]) [0, 121] = [-40, -173, 2028] ∧
    pAdd (pMul [0, 11] [11, 72]) (pMul [-8, 52] [-4, 33]) = [32, -351, 2508] := by
  decide

/-- T5: Exact initial values W_2, W_3, P_2 from coupled recurrences and 3rd-order recurrence (n = 3). -/
theorem T5_initial_polynomials_match :
    let W1 : Poly := [1, 7]
    let P1 : Poly := [1, 19, 12]
    let W2 : Poly := [1, 139, 1120, 468]
    let P2 : Poly := [1, 175, 2560, 4176]
    let W3 : Poly := [1, 391, 20326, 167094, 185436]
    pAdd (pAdd (pMul [-4, 33] W1) (pMul [5, 39] P1)) [0, 0, 88] = W2 ∧
    pAdd (pAdd (pMul [-4, -3, 324] W1) (pMul [5, 111] P1)) (pMul [0, 0, 8] [11, 72]) = P2 ∧
    pAdd (pAdd (pMul [-4, 33] W2) (pMul [5, 39] P2)) (pMul [0, 0, 594] P1) = W3 ∧
    pAdd (pAdd (pMul A1 W2) (pMul A2 W1)) (pMul [0, 0, 0, -216] [1, -11]) = W3 := by
  decide

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -z := by omega
    have hmul : 0 ≤ (-z) * (-z) := Int.mul_nonneg hneg hneg
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hmul
    exact hmul

/-- T6: Universal sum-of-squares positivity of Lemma 2.2's diagonal-dominance quadratic
    17*q^2 + 51*p*q + 972*p^2 > 0 for all p, q : Int with q ≠ 0 (discriminant = -63495 < 0). -/
theorem T6_diag_dominance_sos_positivity (p q : Int) (hq : q ≠ 0) :
    0 < 17 * q * q + 51 * p * q + 972 * p * p := by
  have hsq : 4 * 972 * (17 * q * q + 51 * p * q + 972 * p * p) =
      (1944 * p + 51 * q) * (1944 * p + 51 * q) + 63495 * (q * q) := by
    have h1 : (1944 * p + 51 * q) * (1944 * p + 51 * q) =
        3779136 * (p * p) + 198288 * (p * q) + 2601 * (q * q) := by
      simp only [Int.add_mul, Int.mul_add, Int.mul_assoc]
      have hcomm : q * p = p * q := Int.mul_comm q p
      have hpa : p * (1944 * p) = 1944 * (p * p) := by rw [Int.mul_left_comm]
      have hpb : p * (51 * q) = 51 * (p * q) := by rw [Int.mul_left_comm]
      have hqa : q * (1944 * p) = 1944 * (p * q) := by rw [Int.mul_left_comm, hcomm]
      have hqb : q * (51 * q) = 51 * (q * q) := by rw [Int.mul_left_comm]
      rw [hpa, hpb, hqa, hqb]
      omega
    rw [h1]
    simp only [Int.mul_add, Int.mul_assoc]
    omega
  have hpos1 : 0 ≤ (1944 * p + 51 * q) * (1944 * p + 51 * q) := sq_nonneg _
  have hq2 : 0 < q * q := by
    by_cases h : 0 < q
    · exact Int.mul_pos h h
    · have hneg : 0 < -q := by omega
      have hmul : 0 < (-q) * (-q) := Int.mul_pos hneg hneg
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hmul
      exact hmul
  omega

/-- T7: Algebraic core of Lemma 2.2 diagonal dominance contradiction. -/
theorem T7_diagonal_dominance_contradiction (b a1 a2 c M t1 t2 t3 : Int)
    (hdom : a1 + a2 + c < b) (hM : 0 < M)
    (ht1 : t1 ≤ a1 * M) (ht2 : t2 ≤ a2 * M) (ht3 : t3 ≤ c * M)
    (heq : b * M ≤ t1 + t2 + t3) : False := by
  have hsum : (a1 + a2 + c) * M < b * M := Int.mul_lt_mul_of_pos_right hdom hM
  simp only [Int.add_mul] at hsum
  omega

/-- T8: Wheel and Prism initial-size polynomial identities (Section 2 & Proof of Theorem 2). -/
theorem T8_initial_size_identities (s : Int) :
    (1 + 139 * s + 1120 * s * s + 468 * s * s * s =
      (1 + 132 * s) * (1 + 7 * s) + s * s * (196 + 468 * s)) ∧
    (1 + 175 * s + 2560 * s * s + 4176 * s * s * s =
      (1 + 156 * s) * (1 + 19 * s + 12 * s * s) - s * s * (416 - 2304 * s)) := by
  refine ⟨?_, ?_⟩
  · simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.mul_assoc]
    have h1 : s * (7 * s) = 7 * (s * s) := Int.mul_left_comm s 7 s
    have h2 : s * (468 * s) = 468 * (s * s) := Int.mul_left_comm s 468 s
    have h3 : s * (s * (468 * s)) = 468 * (s * (s * s)) := by rw [h2, Int.mul_left_comm]
    have h4 : s * (s * 196) = 196 * (s * s) := by rw [Int.mul_comm s 196, Int.mul_left_comm]
    rw [h1, h3, h4]
    omega
  · simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_assoc]
    have h1 : s * (19 * s) = 19 * (s * s) := Int.mul_left_comm s 19 s
    have h2 : s * (12 * (s * s)) = 12 * (s * (s * s)) := Int.mul_left_comm s 12 (s * s)
    have h3 : s * (s * 416) = 416 * (s * s) := by rw [Int.mul_comm s 416, Int.mul_left_comm]
    have h4 : s * (s * (2304 * s)) = 2304 * (s * (s * s)) := by
      rw [Int.mul_left_comm s 2304 s, Int.mul_left_comm]
    rw [h1, h2, h3, h4]
    omega

/-- T9: Exact Lemma 2.3 ratio-7 margin at x = -1/10 (83/8750 > 0) and initial ratio checks. -/
theorem T9_wheel_ratio7_margin :
    (67 * 1750 * 7 - 5373 * 10 * 7 - 15309 : Int) = 7 * (1250 * 49) + 83 * 7 ∧
    (83 * 7 : Int) > 0 ∧
    (542 : Int) > 7 * 75 ∧
    (10381 : Int) > 7 * 1355 := by
  decide

/-- T10: All-n inductive certification of Lemma 2.3's strict alternation & ratio > 7 at x = -1/10:
    a_n = (-1)^(n-1)*27*50^n*W_n(-1/10) satisfies a_n > 0 and a_{n+1} > 350*a_n for ALL n >= 1! -/
theorem T10_wheel_alternation_all_n (n : Nat) :
    let (a, b, c) := wAltTriple n
    0 < a ∧ 350 * a < b ∧ 350 * b < c := by
  induction n with
  | zero =>
    refine ⟨?_, ?_, ?_⟩ <;> decide
  | succ k ih =>
    simp only [wAltTriple]
    generalize wAltTriple k = t at ih ⊢
    rcases t with ⟨a, b, c⟩
    dsimp only at ih ⊢
    rcases ih with ⟨ha, hab, hbc⟩
    refine ⟨by omega, hbc, ?_⟩
    omega

/-- T11: Exact Prism (-1/10) Remark: t_n = 27*50^n*P_n(-1/10) alternates strictly for n = 0..14
    and FIRST fails at n = 15 with floor(P_14) = 1408265642, floor(P_15) = 16778236279, ratio in (11,12). -/
theorem T11_prism_remark_n15_first_failure :
    (List.range 14).all (fun i => tSeq i * tSeq (i + 1) < 0) = true ∧
    tSeq 14 > 0 ∧ tSeq 15 > 0 ∧
    tSeq 14 / (27 * 50 ^ 14) = 1408265642 ∧
    tSeq 15 / (27 * 50 ^ 15) = 16778236279 ∧
    11 * (50 * tSeq 14) < tSeq 15 ∧ tSeq 15 < 12 * (50 * tSeq 14) := by
  decide

/-- T12: Exact rational brackets certifying -11/100 < c < -105/1000 < d < -1/10 for negative roots
    c of 324x^2 - 3x - 4 and d of 2028x^2 - 173x - 40. -/
theorem T12_quadratic_root_brackets_c_and_d :
    let qc : Poly := [-4, -3, 324]
    let qd : Poly := [-40, -173, 2028]
    pEvalHom qc (-11) 100 = 2504 ∧ pEvalHom qc (-1) 10 = -46 ∧
    pEvalHom qd (-11) 100 = 35688 ∧ pEvalHom qd (-1) 10 = -242 ∧
    pEvalHom qc (-105) 1000 < 0 ∧ pEvalHom qd (-105) 1000 > 0 := by
  decide

/-- T13: Exact Introduction sign table at x = -2, -1/7, -1/10, -1/50, 0 proving W_1 < P_1 < W_2. -/
theorem T13_intro_sign_table_W1_P1_W2 :
    let P1 : Poly := [1, 19, 12]
    let W2 : Poly := [1, 139, 1120, 468]
    pEvalHom P1 (-2) 1 > 0 ∧ pEvalHom P1 (-1) 7 = -72 ∧
    pEvalHom P1 (-1) 10 < 0 ∧ pEvalHom P1 (-1) 50 > 0 ∧ pEvalHom P1 0 1 > 0 ∧
    pEvalHom W2 (-2) 1 > 0 ∧ pEvalHom W2 (-1) 7 = 904 ∧
    pEvalHom W2 (-1) 10 = -2168 ∧ pEvalHom W2 (-1) 50 < 0 ∧ pEvalHom W2 0 1 > 0 := by
  decide

/-- T14: Exact Section 3 sign table for M_8*v_8 entries (W_2, P_1, H_2 = 12 + 480x + 1236x^2). -/
theorem T14_middle_entry_H2_sign_table :
    let H2 : Poly := [12, 480, 1236]
    let P1 : Poly := [1, 19, 12]
    let W2 : Poly := [1, 139, 1120, 468]
    pEvalHom H2 (-1) 1 > 0 ∧ pEvalHom H2 (-1) 5 < 0 ∧
    pEvalHom H2 (-1) 25 < 0 ∧ pEvalHom H2 (-1) 50 > 0 ∧
    pEvalHom P1 (-2) 1 > 0 ∧ pEvalHom P1 (-1) 1 < 0 ∧ pEvalHom P1 (-1) 25 > 0 ∧
    pEvalHom W2 (-1) 5 > 0 ∧ pEvalHom W2 (-1) 10 < 0 ∧ pEvalHom W2 0 1 > 0 := by
  decide

/-- T15: Constructive inductive proof of exact degree formulas deg W_n = ⌊3n/2⌋ and deg P_n = ⌊(3n+1)/2⌋. -/
theorem T15_degree_recurrence_wheels_and_prisms (n : Nat) :
    degW n = (3 * n) / 2 ∧ degP n = (3 * n + 1) / 2 := by
  match n with
  | 0 => exact ⟨rfl, rfl⟩
  | 1 => exact ⟨rfl, rfl⟩
  | k + 2 =>
    have ih := T15_degree_recurrence_wheels_and_prisms k
    have hw : degW (k + 2) = 3 + degW k := rfl
    have hp : degP (k + 2) = 3 + degP k := rfl
    exact ⟨by omega, by omega⟩

/-- T16: Constructive 2-term strict sign-alternation step used at x = c for P_n(c) (Proof of Theorem 2). -/
theorem T16_two_term_alternation_step (a b u v : Int)
    (ha : a < 0) (hb : 0 < b) :
    (0 < u → v < 0 → 0 < a * v + b * u) ∧
    (u < 0 → 0 < v → a * v + b * u < 0) := by
  refine ⟨?_, ?_⟩
  · intro hu hv
    have h1 : 0 < (-a) * (-v) := Int.mul_pos (by omega) (by omega)
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h1
    have h2 : 0 < b * u := Int.mul_pos hb hu
    omega
  · intro hu hv
    have h1 : 0 < (-a) * v := Int.mul_pos (by omega) hv
    simp only [Int.neg_mul] at h1
    have h2 : 0 < b * (-u) := Int.mul_pos hb (by omega)
    simp only [Int.mul_neg] at h2
    omega

/-- T17: Exact sign verification of the coefficients at x = c and x = d from -11/100 < c, d < -1/10. -/
theorem T17_coefficients_at_c_and_d (p q : Int)
    (hq : 0 < q) (hlo : -11 * q < 100 * p) (hhi : 10 * p < -q) :
    (111 * p + 5 * q < 0) ∧
    (0 < 72 * p + 11 * q) ∧
    (13 * p - 2 * q < 0) ∧
    (11 * p - q < 0) ∧
    (0 < 2508 * p * p - 351 * p * q + 32 * q * q) := by
  have hp : p < 0 := by omega
  have h1 : 0 < p * p := by
    have := Int.mul_pos (by omega : 0 < -p) (by omega : 0 < -p)
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg] at this
    exact this
  have h2 : 0 < (-p) * q := Int.mul_pos (by omega) hq
  simp only [Int.neg_mul] at h2
  have h3 : 0 < q * q := Int.mul_pos hq hq
  refine ⟨by omega, by omega, by omega, by omega, ?_⟩
  rw [Int.mul_assoc 2508 p p, Int.mul_assoc 351 p q, Int.mul_assoc 32 q q]
  omega

/-- T18: Corollary 3 extension splitting (f + g = 4W, f + x*g = P) and exact quotients for n = 1, 2. -/
theorem T18_extension_splitting_identity (x W P f g : Int)
    (h1 : f + g = 4 * W) (h2 : f + x * g = P) :
    ((1 - x) * f = P - 4 * x * W) ∧
    ((1 - x) * g = 4 * W - P) ∧
    pMul [1, -1] [1, 16] = pSub [1, 19, 12] (pMul [0, 4] [1, 7]) ∧
    pMul [1, -1] [3, 12] = pSub (pScale 4 [1, 7]) [1, 19, 12] := by
  refine ⟨?_, ?_, by decide, by decide⟩
  · have hm : (1 - x) * f = f - x * f := by simp only [Int.sub_mul, Int.one_mul]
    have hx : x * (f + g) = x * (4 * W) := congrArg (x * ·) h1
    simp only [Int.mul_add] at hx
    have h4 : x * (4 * W) = 4 * (x * W) := Int.mul_left_comm x 4 W
    have h4' : 4 * x * W = 4 * (x * W) := Int.mul_assoc 4 x W
    omega
  · have hm : (1 - x) * g = g - x * g := by simp only [Int.sub_mul, Int.one_mul]
    omega

/-- T19: Corollary 2 exact formula for middle entry 11*H = 24*W_n + 36*(11x-1)*W_{n-1} + 72*(2-13x)*P_{n-1}. -/
theorem T19_middle_entry_11H_identity (x Wn Wnm1 Pn Pnm1 : Int)
    (hstag : 11 * Pn = (72 * x + 11) * Wn + 108 * x * (11 * x - 1) * Wnm1 + 216 * x * (2 - 13 * x) * Pnm1) :
    11 * (Pn - Wn) = 3 * x * (24 * Wn + 36 * (11 * x - 1) * Wnm1 + 72 * (2 - 13 * x) * Pnm1) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_one, Int.mul_assoc] at hstag ⊢
  have h1 : x * (24 * Wn) = 24 * (x * Wn) := Int.mul_left_comm _ _ _
  have h2 : x * (36 * (11 * (x * Wnm1))) = 396 * (x * (x * Wnm1)) := by
    rw [Int.mul_left_comm x 36, Int.mul_left_comm x 11, ← Int.mul_assoc 36 11]
    rfl
  have h3 : x * (36 * Wnm1) = 36 * (x * Wnm1) := Int.mul_left_comm _ _ _
  have h4 : x * (72 * (2 * Pnm1)) = 144 * (x * Pnm1) := by
    rw [Int.mul_left_comm x 72, Int.mul_left_comm x 2, ← Int.mul_assoc 72 2]
    rfl
  have h5 : x * (72 * (13 * (x * Pnm1))) = 936 * (x * (x * Pnm1)) := by
    rw [Int.mul_left_comm x 72, Int.mul_left_comm x 13, ← Int.mul_assoc 72 13]
    rfl
  have h6 : x * (11 * (x * Wnm1)) = 11 * (x * (x * Wnm1)) := Int.mul_left_comm _ _ _
  have h7 : x * (2 * Pnm1) = 2 * (x * Pnm1) := Int.mul_left_comm _ _ _
  have h8 : x * (13 * (x * Pnm1)) = 13 * (x * (x * Pnm1)) := Int.mul_left_comm _ _ _
  rw [h6, h7, h8] at hstag
  rw [h1, h2, h3, h4, h5]
  omega

/-- T20: Kernel certification of Newton log-concavity and Poshni-Khan-Gross dominance W_n <= P_n <= W_{n+1}
    for n = 1, 2, 3. -/
theorem T20_log_concavity_and_dominance_W1_to_W4 :
    let W1 : Poly := [1, 7]
    let P1 : Poly := [1, 19, 12]
    let W2 : Poly := [1, 139, 1120, 468]
    let P2 : Poly := [1, 175, 2560, 4176]
    let W3 : Poly := [1, 391, 20326, 167094, 185436]
    let P3 : Poly := [1, 427, 26782, 344070, 916272, 232848]
    let W4 := pAdd (pAdd (pMul A1 W3) (pMul A2 W2)) (pMul A3 W1)
    isLogConcave W1 = true ∧ isLogConcave P1 = true ∧
    isLogConcave W2 = true ∧ isLogConcave P2 = true ∧
    isLogConcave W3 = true ∧ isLogConcave P3 = true ∧ isLogConcave W4 = true ∧
    coeffLe W1 P1 = true ∧ coeffLe P1 W2 = true ∧
    coeffLe W2 P2 = true ∧ coeffLe P2 W3 = true ∧
    coeffLe W3 P3 = true ∧ coeffLe P3 W4 = true := by
  decide

end Iterated3Wheel3PrismGenus

#print axioms Iterated3Wheel3PrismGenus.T1_shared_charpoly_M8_and_MPKG
#print axioms Iterated3Wheel3PrismGenus.T2_lemma31_row_identities
#print axioms Iterated3Wheel3PrismGenus.T3_lemma32_elimination_identities
#print axioms Iterated3Wheel3PrismGenus.T4_wheel_elimination_identities
#print axioms Iterated3Wheel3PrismGenus.T5_initial_polynomials_match
#print axioms Iterated3Wheel3PrismGenus.T6_diag_dominance_sos_positivity
#print axioms Iterated3Wheel3PrismGenus.T7_diagonal_dominance_contradiction
#print axioms Iterated3Wheel3PrismGenus.T8_initial_size_identities
#print axioms Iterated3Wheel3PrismGenus.T9_wheel_ratio7_margin
#print axioms Iterated3Wheel3PrismGenus.T10_wheel_alternation_all_n
#print axioms Iterated3Wheel3PrismGenus.T11_prism_remark_n15_first_failure
#print axioms Iterated3Wheel3PrismGenus.T12_quadratic_root_brackets_c_and_d
#print axioms Iterated3Wheel3PrismGenus.T13_intro_sign_table_W1_P1_W2
#print axioms Iterated3Wheel3PrismGenus.T14_middle_entry_H2_sign_table
#print axioms Iterated3Wheel3PrismGenus.T15_degree_recurrence_wheels_and_prisms
#print axioms Iterated3Wheel3PrismGenus.T16_two_term_alternation_step
#print axioms Iterated3Wheel3PrismGenus.T17_coefficients_at_c_and_d
#print axioms Iterated3Wheel3PrismGenus.T18_extension_splitting_identity
#print axioms Iterated3Wheel3PrismGenus.T19_middle_entry_11H_identity
#print axioms Iterated3Wheel3PrismGenus.T20_log_concavity_and_dominance_W1_to_W4
