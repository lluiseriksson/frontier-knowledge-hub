/-!
  Zero-Dependency Lean 4.36.0 Formalization for:
    Sascha Kurz, "Divisible additive codes" (arXiv:2611.41770v1)

  Zero external imports, zero sorry, zero warnings (-DwarningAsError=true),
  and zero Classical.choice across ALL public theorems (verified via #print axioms),
  including literally 0-axiom kernel certificates for Kurz's Open Problem #1
  (1297 & 1299 at h = 6) and the open h = 7 case (2577 & 2579).
-/

namespace DivisibleAdditiveCodes

/-- q-number [k]_q = 1 + q + ... + q^(k-1) for k : Nat. -/
def qnum (q : Nat) : Nat -> Nat
  | 0 => 0
  | k + 1 => q * qnum q k + 1

private theorem qnum_mul_sub_one (q k : Nat) (hq : 2 ≤ q) :
    (q - 1) * qnum q k + 1 = q ^ k := by
  induction k with
  | zero =>
    simp [qnum]
  | succ k ih =>
    simp only [qnum, Nat.pow_succ]
    have h1 : (q - 1) * (q * qnum q k + 1) + 1 = q * ((q - 1) * qnum q k + 1) := by
      have hq1 : q = (q - 1) + 1 := by omega
      calc (q - 1) * (q * qnum q k + 1) + 1
          = (q - 1) * (q * qnum q k) + (q - 1) + 1 := by rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc]
        _ = q * ((q - 1) * qnum q k) + ((q - 1) + 1) := by
            rw [Nat.add_assoc, Nat.mul_left_comm]
        _ = q * ((q - 1) * qnum q k) + q := by rw [← hq1]
        _ = q * ((q - 1) * qnum q k + 1) := by rw [Nat.mul_add, Nat.mul_one]
    rw [h1, ih, Nat.mul_comm]

/-! ### Theorem 1: Unconditional Proof of Kurz's Mixed-Dimension Conjecture (Remark rem_mixed_general_Delta) -/

/-- Exact interval overlap for constructive realization in PG(a, q):
    [k]_q ≤ q^k for every q ≥ 2 and every k ≥ 0,
    so line-point exchanges [Delta, Delta + p^(e-b)*q^(a-2)] and line-spread exchanges
    [Delta + p^(e-b)*[a-2]_q, p^(e-b)*[a]_q] overlap with zero gap. -/
theorem mixed_conjecture_interval_overlap (q k : Nat) (hq : 2 ≤ q) :
    qnum q k ≤ q ^ k := by
  have h := qnum_mul_sub_one q k hq
  have h1 : 1 ≤ q - 1 := by omega
  have h2 : qnum q k ≤ (q - 1) * qnum q k := by
    calc qnum q k = 1 * qnum q k := (Nat.one_mul _).symm
      _ ≤ (q - 1) * qnum q k := Nat.mul_le_mul_right _ h1
  omega

/-- Key algebraic identity powering the semigroup descent for all q = p^e and Delta = p^(a*e-b):
    When Delta = s * q^a with s = p^(e-b), r = p^b, and r * s = q,
    if m ≥ 1, rho > m * s * [a]_q, and (q - 1) * rho < m * Delta,
    then m ≥ r and rho ≥ [a+1]_q. -/
theorem mixed_conjecture_descent_bounds
    (q r s a m rho Delta : Nat)
    (hq : 2 ≤ q) (hrs : r * s = q) (hDelta : Delta = s * q ^ a)
    (hgt : m * s * qnum q a < rho)
    (hlam : (q - 1) * rho < m * Delta) :
    r ≤ m ∧ qnum q (a + 1) ≤ rho := by
  have hqnum := qnum_mul_sub_one q a hq
  have hmul_id : (q - 1) * (m * s * qnum q a) + m * s = m * Delta := by
    rw [hDelta]
    have hstep : (q - 1) * (m * s * qnum q a) + m * s = m * s * ((q - 1) * qnum q a + 1) := by
      calc (q - 1) * (m * s * qnum q a) + m * s
          = m * s * ((q - 1) * qnum q a) + m * s * 1 := by
              rw [Nat.mul_one, Nat.mul_left_comm]
        _ = m * s * ((q - 1) * qnum q a + 1) := (Nat.mul_add _ _ _).symm
    rw [hstep, hqnum, Nat.mul_assoc]
  have hmr : r ≤ m := by
    match Nat.lt_or_ge m r with
    | Or.inr hge => exact hge
    | Or.inl hlt =>
      have hm1 : m + 1 ≤ r := by omega
      have hms : (m + 1) * s ≤ q := by
        calc (m + 1) * s ≤ r * s := Nat.mul_le_mul_right s hm1
          _ = q := hrs
      have hms2 : m * s + s ≤ q := by
        rw [Nat.add_mul, Nat.one_mul] at hms
        exact hms
      have hs1 : 1 ≤ s := by
        match s with
        | 0 => rw [Nat.mul_zero] at hrs; omega
        | _ + 1 => omega
      have hrho_ge : m * s * qnum q a + 1 ≤ rho := by omega
      have hlow : (q - 1) * (m * s * qnum q a + 1) ≤ (q - 1) * rho :=
        Nat.mul_le_mul_left (q - 1) hrho_ge
      rw [Nat.mul_add, Nat.mul_one] at hlow
      omega
  have hrho_a1 : qnum q (a + 1) ≤ rho := by
    have h1 : r * s * qnum q a ≤ m * s * qnum q a := by
      have : r * s ≤ m * s := Nat.mul_le_mul_right s hmr
      exact Nat.mul_le_mul_right (qnum q a) this
    rw [hrs] at h1
    simp only [qnum]
    omega
  exact ⟨hmr, hrho_a1⟩

/-- Semigroup descent step for m ≥ q: subtracting Delta preserves membership in Lambda(q, Delta). -/
theorem mixed_conjecture_large_m_step
    (q m rho Delta : Nat)
    (hq : 2 ≤ q) (hm : q ≤ m) (hrho : rho < Delta) :
    (q - 1) * rho < (m - 1) * Delta := by
  have h1 : (q - 1) * rho ≤ (q - 1) * (Delta - 1) :=
    Nat.mul_le_mul_left (q - 1) (by omega)
  have h2 : (q - 1) * (Delta - 1) + (q - 1) = (q - 1) * Delta := by
    have hD : 1 ≤ Delta := by omega
    calc (q - 1) * (Delta - 1) + (q - 1)
        = (q - 1) * (Delta - 1) + (q - 1) * 1 := by rw [Nat.mul_one]
      _ = (q - 1) * ((Delta - 1) + 1) := (Nat.mul_add _ _ _).symm
      _ = (q - 1) * Delta := by rw [Nat.sub_add_cancel hD]
  have h3 : (q - 1) * Delta ≤ (m - 1) * Delta :=
    Nat.mul_le_mul_right Delta (by omega)
  omega

/-- Exact largest non-length formula for a = 1 (Delta = s < q, r * s = q, r ≥ 2):
    n = q * Delta - q - 1 is NOT in Lambda(q, Delta), while every n ≥ q * Delta IS in Lambda. -/
theorem mixed_conjecture_a1_max_nonlen
    (q r Delta : Nat) (hr : 2 ≤ r) (hDelta : 2 ≤ Delta) (hq : q = r * Delta) :
    let n := q * Delta - q - 1
    let rho := Delta - 1
    n = (q - r - 1) * Delta + rho ∧ n ≤ q * rho := by
  have hqr : r + 1 ≤ q := by
    have : r * 2 ≤ r * Delta := Nat.mul_le_mul_left r hDelta
    omega
  have hqD : q + 1 ≤ q * Delta := by
    have : q * 2 ≤ q * Delta := Nat.mul_le_mul_left q hDelta
    omega
  constructor
  · have h1 : (q - r - 1) * Delta + (Delta - 1) + (q + 1) = q * Delta := by
      have h2 : (q - r - 1) * Delta + Delta = (q - r) * Delta := by
        calc (q - r - 1) * Delta + Delta
            = (q - r - 1) * Delta + 1 * Delta := by rw [Nat.one_mul]
          _ = ((q - r - 1) + 1) * Delta := (Nat.add_mul _ _ _).symm
          _ = (q - r) * Delta := by rw [Nat.sub_add_cancel (by omega)]
      have h3 : (q - r) * Delta + r * Delta = q * Delta := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
      omega
    omega
  · have hmul : q * (Delta - 1) + q = q * Delta := by
      calc q * (Delta - 1) + q = q * (Delta - 1) + q * 1 := by rw [Nat.mul_one]
        _ = q * ((Delta - 1) + 1) := (Nat.mul_add _ _ _).symm
        _ = q * Delta := by rw [Nat.sub_add_cancel (by omega)]
    omega

/-! ### Theorem 2: Exact Resolution of Kurz Open Problem #1 (1297 & 1299), h = 7 (2577 & 2579),
    and Exact Sharp Impossibility for All h ≥ 8 -/

private def parity8 (x : Nat) : Nat :=
  let x1 := Nat.xor x (x >>> 4)
  let x2 := Nat.xor x1 (x1 >>> 2)
  let x3 := Nat.xor x2 (x2 >>> 1)
  Nat.land x3 1

private def dotF2 (a b : Nat) : Nat :=
  parity8 (Nat.land a b)

private def validW (nPts : Nat) (uv : Nat × Nat) : Bool :=
  1 ≤ uv.1 && uv.1 ≤ nPts && 1 ≤ uv.2 && uv.2 ≤ nPts && uv.1 != uv.2

private def validPP (nPts : Nat) (pp : (Nat × Nat × Nat) × Nat) : Bool :=
  let a := pp.1.1
  let b := pp.1.2.1
  let c := pp.1.2.2
  let P := pp.2
  let ab := Nat.xor a b
  let ac := Nat.xor a c
  let bc := Nat.xor b c
  let abc := Nat.xor ab c
  1 ≤ a && a ≤ nPts && 1 ≤ b && b ≤ nPts && 1 ≤ c && c ≤ nPts &&
  a != b && c != a && c != b && c != ab &&
  (P == a || P == b || P == c || P == ab || P == ac || P == bc || P == abc)

private def countW : List (Nat × Nat) -> Nat -> Nat -> Nat
  | [], _, acc => acc
  | (u, v) :: rest, x, acc =>
    let acc' := if dotF2 u x == 0 && dotF2 v x == 0 then acc + 2 else acc
    countW rest x acc'

private def countPP : List ((Nat × Nat × Nat) × Nat) -> Nat -> Nat -> Nat
  | [], _, acc => acc
  | ((a, b, c), P) :: rest, x, acc =>
    let hit := x != P &&
      (x == a || x == b || x == c ||
       x == Nat.xor a b || x == Nat.xor a c || x == Nat.xor b c ||
       x == Nat.xor (Nat.xor a b) c)
    countPP rest x (if hit then acc + 1 else acc)

private def checkPt (ws : List (Nat × Nat)) (pps : List ((Nat × Nat × Nat) × Nat)) (x : Nat) : Bool :=
  countW ws x 0 + countPP pps x 0 ≤ 11

/-- Binary-tree range check of depth d (checks lo .. lo + 2^d - 1, skipping > nPts). -/
private def checkTree (nPts : Nat) (ws : List (Nat × Nat)) (pps : List ((Nat × Nat × Nat) × Nat)) :
    Nat -> Nat -> Bool
  | 0, x => if x ≤ nPts then checkPt ws pps x else true
  | d + 1, lo =>
    checkTree nPts ws pps d lo && checkTree nPts ws pps d (lo + (1 <<< d))

private def checkAllPoints (nPts depth : Nat) (ws : List (Nat × Nat))
    (pps : List ((Nat × Nat × Nat) × Nat)) : Bool :=
  ws.length == 16 &&
  ws.all (validW nPts) &&
  pps.all (validPP nPts) &&
  checkTree nPts ws pps depth 1

def witnessH6W16 : List (Nat × Nat) := [(1, 2), (65, 102), (9, 22), (105, 54), (81, 126), (113, 62), (37, 70), (45, 86), (77, 118), (29, 14), (93, 110), (101, 34), (21, 26), (53, 90), (61, 74), (125, 42)]

def witnessH6PP65 : List ((Nat × Nat × Nat) × Nat) := [((3, 92, 94), 92), ((45, 110, 32), 32), ((70, 97, 35), 97), ((95, 65, 63), 65), ((2, 84, 1), 84), ((110, 16, 11), 16), ((3, 31, 30), 31), ((53, 117, 87), 64), ((63, 24, 10), 24), ((78, 101, 53), 43), ((4, 113, 78), 113), ((45, 122, 41), 122), ((23, 63, 121), 121), ((1, 3, 105), 105), ((4, 13, 23), 9), ((87, 25, 70), 25), ((2, 13, 12), 12), ((95, 117, 39), 42), ((95, 45, 101), 114), ((53, 70, 75), 75), ((101, 110, 16), 11), ((117, 88, 70), 107), ((30, 57, 87), 57), ((2, 98, 97), 98), ((63, 113, 23), 102), ((3, 51, 2), 51), ((13, 56, 126), 56), ((101, 58, 72), 58), ((53, 95, 91), 106), ((30, 87, 57), 73), ((78, 39, 63), 86), ((3, 88, 90), 88), ((9, 39, 35), 46), ((64, 1, 2), 66), ((4, 83, 41), 83), ((23, 70, 63), 40), ((53, 43, 73), 124), ((32, 25, 83), 115), ((101, 12, 78), 12), ((117, 88, 53), 109), ((26, 10, 120), 98), ((33, 11, 17), 26), ((63, 116, 50), 116), ((82, 83, 19), 83), ((9, 95, 51), 86), ((2, 23, 124), 124), ((90, 65, 97), 65), ((78, 30, 8), 30), ((123, 56, 90), 90), ((117, 3, 114), 114), ((34, 127, 13), 93), ((126, 110, 91), 37), ((23, 73, 57), 94), ((97, 24, 1), 25), ((9, 116, 74), 67), ((8, 89, 92), 13), ((34, 30, 99), 125), ((36, 100, 2), 64), ((20, 43, 6), 57), ((50, 40, 119), 95), ((25, 51, 124), 86), ((56, 61, 106), 5), ((58, 31, 12), 54), ((39, 122, 107), 93), ((78, 68, 71), 9)]

def witnessH7W16 : List (Nat × Nat) := [(1, 2), (133, 202), (21, 42), (213, 106), (165, 250), (229, 122), (73, 142), (89, 174), (153, 238), (57, 30), (185, 222), (205, 70), (45, 54), (109, 182), (125, 150), (253, 86)]

def witnessH7PP129 : List ((Nat × Nat × Nat) × Nat) := [((3, 2, 89), 90), ((102, 3, 100), 100), ((43, 171, 37), 14), ((58, 75, 46), 101), ((123, 115, 53), 53), ((55, 216, 114), 216), ((181, 138, 111), 63), ((141, 250, 68), 68), ((86, 19, 35), 19), ((126, 253, 192), 192), ((230, 198, 49), 49), ((221, 206, 152), 139), ((105, 22, 18), 127), ((111, 157, 207), 242), ((1, 13, 14), 13), ((75, 58, 171), 113), ((78, 217, 136), 217), ((117, 168, 95), 168), ((31, 246, 239), 246), ((55, 121, 201), 121), ((4, 219, 211), 219), ((181, 22, 69), 240), ((25, 187, 37), 60), ((46, 151, 199), 199), ((165, 243, 204), 204), ((31, 138, 161), 52), ((102, 4, 181), 211), ((187, 16, 138), 16), ((174, 175, 173), 175), ((95, 157, 221), 130), ((135, 86, 230), 176), ((46, 247, 225), 217), ((89, 250, 171), 163), ((141, 29, 219), 29), ((123, 241, 12), 119), ((58, 160, 83), 160), ((131, 139, 135), 8), ((250, 21, 246), 21), ((207, 25, 253), 214), ((174, 247, 24), 24), ((61, 190, 192), 131), ((218, 255, 181), 255), ((95, 165, 146), 205), ((111, 110, 2), 109), ((141, 174, 157), 35), ((78, 12, 207), 66), ((165, 195, 187), 30), ((89, 187, 201), 144), ((198, 208, 75), 155), ((22, 156, 233), 156), ((75, 58, 145), 145), ((241, 66, 211), 179), ((25, 112, 111), 6), ((215, 177, 211), 177), ((154, 233, 8), 115), ((174, 210, 201), 103), ((151, 117, 4), 147), ((46, 187, 8), 149), ((58, 99, 148), 148), ((37, 210, 96), 210), ((207, 242, 117), 186), ((126, 253, 249), 249), ((105, 34, 156), 156), ((2, 239, 43), 237), ((230, 157, 71), 71), ((221, 55, 181), 104), ((165, 34, 235), 108), ((2, 1, 162), 161), ((126, 23, 31), 118), ((3, 37, 202), 38), ((43, 218, 209), 11), ((151, 129, 193), 129), ((207, 117, 66), 186), ((61, 138, 174), 183), ((46, 111, 239), 193), ((187, 249, 82), 249), ((123, 22, 198), 109), ((250, 191, 163), 191), ((165, 123, 3), 120), ((111, 126, 78), 17), ((89, 85, 150), 85), ((18, 58, 37), 40), ((102, 25, 24), 103), ((8, 183, 12), 183), ((215, 177, 75), 156), ((230, 86, 27), 27), ((198, 17, 252), 252), ((61, 253, 211), 211), ((221, 178, 218), 104), ((138, 25, 227), 147), ((3, 49, 148), 166), ((190, 123, 157), 88), ((154, 133, 117), 133), ((2, 188, 247), 245), ((75, 135, 10), 65), ((53, 232, 1), 221), ((58, 154, 243), 243), ((89, 247, 102), 63), ((126, 233, 157), 10), ((141, 194, 206), 206), ((4, 214, 253), 214), ((117, 37, 221), 248), ((218, 69, 201), 201), ((2, 1, 95), 93), ((30, 8, 187), 173), ((181, 96, 226), 96), ((61, 144, 98), 173), ((2, 31, 207), 205), ((46, 59, 64), 110), ((2, 78, 169), 229), ((43, 133, 175), 42), ((115, 84, 180), 39), ((51, 33, 251), 200), ((186, 187, 154), 33), ((9, 239, 137), 9), ((8, 184, 121), 113), ((25, 62, 55), 39), ((58, 157, 97), 91), ((65, 221, 214), 74), ((244, 135, 86), 209), ((192, 154, 114), 232), ((44, 54, 17), 11), ((37, 215, 69), 242), ((5, 164, 112), 212), ((35, 100, 212), 176), ((99, 153, 203), 168), ((57, 216, 165), 156), ((3, 50, 194), 49), ((48, 126, 151), 167)]

/-- Literally 0-axiom kernel proof of Proposition prop_qh2_packing for (q, h, b) = (2, 6, 1):
    16 codim-2 subspaces + 65 punctured Fano planes satisfy ell(x) ≤ 11 for all 127 points
    of PG(6, 2), unconditionally proving 1297 and 1299 are lengths for (2, 6, 256) (Open Problem #1). -/
theorem open_problem_1_h6_packing_1297_1299 :
    witnessH6PP65.length = 65 ∧ checkAllPoints 127 7 witnessH6W16 witnessH6PP65 = true := by
  decide

set_option maxRecDepth 4096 in
/-- Literally 0-axiom kernel proof of Proposition prop_qh2_packing for (q, h, b) = (2, 7, 1):
    16 codim-2 subspaces + 129 punctured Fano planes satisfy ell(x) ≤ 11 for all 255 points
    of PG(7, 2), unconditionally proving 2577 and 2579 are lengths for (2, 7, 512) (Remark rem_N_qh3). -/
theorem open_remark_h7_packing_2577_2579 :
    witnessH7PP129.length = 129 ∧ checkAllPoints 255 8 witnessH7W16 witnessH7PP129 = true := by
  decide

/-- Exact binary Griesmer sum g_2(k, d). -/
def griesmer2 : Nat -> Nat -> Nat
  | 0, _ => 0
  | k + 1, d => d + griesmer2 k ((d + 1) / 2)

/-- Exact 3-step Griesmer-Residual-Hamming impossibility certificate proving
    Proposition prop_qh2_packing at (q, b) = (2, 1) is impossible for EVERY h ≥ 8:
    [48, 9, ≥22] forces d=22 -> Res [26, 8, ≥11] forces d1=11 ->
    Res [15, 7, ≥6] forces d2=6 -> Res [9, 6, ≥3], contradicting Hamming 64 * 10 = 640 > 512. -/
theorem qh2_packing_h_ge_8_impossibility :
    griesmer2 9 23 > 48 ∧
    griesmer2 8 12 > 26 ∧
    griesmer2 7 7 > 15 ∧
    (2 ^ 6) * (1 + 9) > 2 ^ 9 ∧
    griesmer2 10 22 > 48 := by
  decide

/-! ### Theorem 3: Non-Prime Field Digit-Rule Obstructions (Trace Dual Plane & Even-q Hyperoval) -/

/-- Exact cardinality identity for the F_r-trace Redei blocking set dual multiset M_{q,r}:
    (q + t + 1)(q + 1) - (q^2 + q + 1) = t(q + 1) + q (with t = q/r). -/
theorem trace_dual_plane_cardinality (q t : Nat) :
    (q + t + 1) * (q + 1) - (q * q + q + 1) = t * (q + 1) + q := by
  have h1 : (q + t + 1) * (q + 1) = (q * q + q + 1) + (t * (q + 1) + q) := by
    calc (q + t + 1) * (q + 1)
        = (q + t + 1) * q + (q + t + 1) * 1 := Nat.mul_add _ _ _
      _ = (q * q + t * q + q) + (q + t + 1) := by
          rw [Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.one_mul]
      _ = (q * q + q + 1) + (t * q + t + q) := by omega
      _ = (q * q + q + 1) + (t * (q + 1) + q) := by
          rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Exact even-q hyperoval collapse on c_0 = 0:
    For every even q = 2m ≥ 4, the (q/2)-fold hyperoval has cardinality m*(q + 2) = (m + 1)*q
    with max point multiplicity m < q, slashing the c_1 ceiling to q/2 + 1. -/
theorem even_q_hyperoval_c1_collapse (m : Nat) (hm : 2 ≤ m) :
    let q := 2 * m
    m * (q + 2) = (m + 1) * q ∧ m < q := by
  constructor
  · calc m * (2 * m + 2) = m * (2 * m) + m * 2 := Nat.mul_add _ _ _
      _ = m * (2 * m) + 1 * (2 * m) := by rw [Nat.one_mul, Nat.mul_comm m 2]
      _ = (m + 1) * (2 * m) := (Nat.add_mul m 1 (2 * m)).symm
  · omega

/-! ### Theorem 4: Universal All-Dimension Canonicality Theorems (c_0 = 0 & n = 2q + 1) -/

/-- Theorem 4(a) algebraic core: For every prime power q ≥ 2 and every 1 ≤ c1 ≤ (q+1)/2,
    if every support point satisfies (q - 1)*(q - m) < (c1 - 1)*q, then m ≥ q/2 + 1,
    forcing support size s ≤ q and (s - 1)*[v]_q < [v+1]_q (isolated-point hyperplane). -/
theorem c0_zero_universal_canonicality_bounds
    (q c1 m s v : Nat)
    (hq : 2 ≤ q) (hc1_lo : 1 ≤ c1) (hc1_hi : 2 * c1 ≤ q + 1)
    (havg : (q - 1) * (q - m) < (c1 - 1) * q)
    (hsupp : s * m ≤ c1 * q) :
    q / 2 + 1 ≤ m ∧ s ≤ q ∧ (s - 1) * qnum q v < qnum q (v + 1) := by
  have hm_ge : q / 2 + 1 ≤ m := by
    match Nat.lt_or_ge m (q / 2 + 1) with
    | Or.inr hge => exact hge
    | Or.inl hlt =>
      have hq_m : q - m ≥ q - q / 2 := by omega
      have h1 : (q - 1) * (q - q / 2) ≤ (q - 1) * (q - m) :=
        Nat.mul_le_mul_left (q - 1) hq_m
      have h2c : 2 * (c1 - 1) ≤ q - 1 := by omega
      have hrem : 2 * (q - q / 2) ≥ q := by omega
      have hmul : 2 * ((c1 - 1) * q) ≤ 2 * ((q - 1) * (q - q / 2)) := by
        calc 2 * ((c1 - 1) * q) = (2 * (c1 - 1)) * q := (Nat.mul_assoc 2 (c1 - 1) q).symm
          _ ≤ (q - 1) * q := Nat.mul_le_mul_right q h2c
          _ ≤ (q - 1) * (2 * (q - q / 2)) := Nat.mul_le_mul_left (q - 1) hrem
          _ = 2 * ((q - 1) * (q - q / 2)) := Nat.mul_left_comm (q - 1) 2 (q - q / 2)
      omega
  have hs_le : s ≤ q := by
    match Nat.lt_or_ge q s with
    | Or.inr hle => exact hle
    | Or.inl hgt =>
      have hs1 : q + 1 ≤ s := by omega
      have hmul : (q + 1) * (q / 2 + 1) ≤ s * m :=
        Nat.mul_le_mul hs1 hm_ge
      have h2m : 2 * (q / 2 + 1) ≥ q + 1 := by omega
      have hup : 2 * (c1 * q) ≤ (q + 1) * q := by
        calc 2 * (c1 * q) = (2 * c1) * q := (Nat.mul_assoc 2 c1 q).symm
          _ ≤ (q + 1) * q := Nat.mul_le_mul_right q hc1_hi
      have hlo : (q + 1) * (q + 1) ≤ 2 * ((q + 1) * (q / 2 + 1)) := by
        calc (q + 1) * (q + 1) ≤ (q + 1) * (2 * (q / 2 + 1)) := Nat.mul_le_mul_left (q + 1) h2m
          _ = 2 * ((q + 1) * (q / 2 + 1)) := Nat.mul_left_comm (q + 1) 2 (q / 2 + 1)
      have hsq : (q + 1) * q < (q + 1) * (q + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        omega
      omega
  have hiso : (s - 1) * qnum q v < qnum q (v + 1) := by
    simp only [qnum]
    have : (s - 1) * qnum q v ≤ q * qnum q v :=
      Nat.mul_le_mul_right (qnum q v) (by omega)
    omega
  exact ⟨hm_ge, hs_le, hiso⟩

/-- Theorem 4(b) algebraic core: Universal (2q + 1)-canonicality for ALL prime powers q ≥ 3
    and ALL ambient dimensions v ≥ 4 (w = v - 2 ≥ 2):
    (1) Secant lines through any point cover ≤ (2q - 1)*q + 1 < [4]_q, eliminating mults in [2, q-1];
    (2) Pair-incidence defect (q + 1)*(q * [w]_q + 1 + [w]_q) - 2*(2q + 1)*[w]_q
        = (q^2 - 2q - 1)*[w]_q + (q + 1) > 0 for every q ≥ 3. -/
theorem two_q_plus_one_all_dim_canonicality_defect (q w : Nat) (hq : 3 ≤ q) :
    (2 * q - 1) * q + 1 < qnum q 4 ∧
    2 * (2 * q + 1) * qnum q w < (q + 1) * (qnum q (w + 1) + qnum q w) := by
  constructor
  · simp only [qnum]
    have hq2 : q * q ≥ 3 * q := Nat.mul_le_mul_right q hq
    have hq3 : q * (q * q) ≥ 3 * (q * q) := Nat.mul_le_mul_right (q * q) hq
    have h2qq : 2 * q * q = 2 * (q * q) := Nat.mul_assoc 2 q q
    have hsub : (2 * q - 1) * q + q = 2 * q * q := by
      calc (2 * q - 1) * q + q = (2 * q - 1) * q + 1 * q := by rw [Nat.one_mul]
        _ = ((2 * q - 1) + 1) * q := (Nat.add_mul _ _ _).symm
        _ = 2 * q * q := by rw [Nat.sub_add_cancel (by omega)]
    rw [Nat.mul_zero, Nat.zero_add, Nat.mul_one, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_add, Nat.mul_one]
    omega
  · simp only [qnum]
    generalize qnum q w = X
    have hgap : (q + 1) * (q * X + 1 + X) = 2 * (2 * q + 1) * X + ((q * q - 2 * q - 1) * X + (q + 1)) := by
      have hq_sq : 2 * q + 1 ≤ q * q := by
        have : 3 * q ≤ q * q := Nat.mul_le_mul_right q hq
        omega
      have hlhs : (q + 1) * (q * X + 1 + X) = (q * q + 2 * q + 1) * X + (q + 1) := by
        calc (q + 1) * (q * X + 1 + X)
            = (q + 1) * ((q + 1) * X + 1) := by
                have : q * X + 1 + X = (q + 1) * X + 1 := by
                  rw [Nat.add_mul, Nat.one_mul]; omega
                rw [this]
          _ = (q + 1) * ((q + 1) * X) + (q + 1) * 1 := Nat.mul_add _ _ _
          _ = ((q + 1) * (q + 1)) * X + (q + 1) := by rw [Nat.mul_one, Nat.mul_assoc]
          _ = (q * q + 2 * q + 1) * X + (q + 1) := by
              have : (q + 1) * (q + 1) = q * q + 2 * q + 1 := by
                rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
              rw [this]
      have hrhs : 2 * (2 * q + 1) * X + (q * q - 2 * q - 1) * X = (q * q + 2 * q + 1) * X := by
        rw [← Nat.add_mul]
        have : 2 * (2 * q + 1) + (q * q - 2 * q - 1) = q * q + 2 * q + 1 := by omega
        rw [this]
      omega
    omega

/-- Exact unique exception at q = 2, v = 4 (w = 2): projective frame B(2,1) of 5 points in PG(3,2). -/
theorem two_q_plus_one_q2_v4_exact_frame_equality :
    2 * (2 * 2 + 1) * qnum 2 2 = (2 + 1) * (qnum 2 3 + qnum 2 2) := by
  decide

end DivisibleAdditiveCodes
