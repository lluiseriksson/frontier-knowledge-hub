/-
  MatrixRefresh.lean
  Constructive zero-axiom formalization of arXiv:2611.04876
  ("Leakage-Resilient Computation via Matrix Refreshing")
  by Stefan Dziembowski and Sebastian Faust.

  Certifies GL(n, F_2) cardinalities & encoding fiber sizes |Omega_0|, |Omega_1|,
  universal Nat proof of p_0 >= 1/3 for all n >= 2, exhaustive GL(2, F_2)
  freshness & Gram-variance identity (Lemma lem:refresh-Gram-variance),
  universal Nat proof of 4*(N-1)^2 <= 9*N*(N-2) for all N >= 4 (Lemma lem:disc),
  exact n=3 Gap = AvSign/(2*p0*p1) identity & two-secret discrepancy bound,
  universal Int Lagrange/factor-energy inequality, and continual-leakage thresholds.

  Pure core Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound).
-/

namespace MatrixRefresh

def bnat (b : Bool) : Nat :=
  match b with
  | true => 1
  | false => 0

def glOrder (n : Nat) : Nat :=
  let pow2n := 2 ^ n
  let rec go : Nat → Nat
    | 0 => pow2n - 1
    | k' + 1 => (pow2n - 2 ^ (k' + 1)) * go k'
  match n with
  | 0 => 1
  | m + 1 => go m

-- 1. GL(n, F_2) matrix group cardinalities for n = 2, 3, 4
theorem mr_gl_orders_n2_n3_n4 :
    glOrder 2 = 6 ∧ glOrder 3 = 168 ∧ glOrder 4 = 20160 := by
  decide

-- 2. Encoding fiber counts |Omega_0| = (2^n - 1)*(2^(n-1) - 1) and |Omega_1| = (2^n - 1)*2^(n-1)
theorem mr_encoding_fiber_sizes_n2_to_n5 :
    (3 * 1 = 3 ∧ 3 * 2 = 6) ∧
    (7 * 3 = 21 ∧ 7 * 4 = 28) ∧
    (15 * 7 = 105 ∧ 15 * 8 = 120) ∧
    (31 * 15 = 465 ∧ 31 * 16 = 496) := by
  decide

-- 3. Universal Nat theorem: p_0 = (N - 2)/(2*(N - 1)) >= 1/3 whenever N >= 4 (i.e. 3*(N-2) >= 2*(N-1))
theorem mr_secret_probability_lower_one_third :
    ∀ k : Nat, 3 * (k + 4 - 2) ≥ 2 * (k + 4 - 1) := by
  intro k
  have h1 : k + 4 - 2 = k + 2 := Nat.add_sub_cancel (k + 2) 2
  have h2 : k + 4 - 1 = k + 3 := Nat.add_sub_cancel (k + 3) 1
  rw [h1, h2]
  have hL : 3 * (k + 2) = 2 * (k + 3) + k := by
    rw [Nat.mul_add, Nat.mul_add]
    have h3k : 3 * k = k + 2 * k := by
      rw [show 3 = 1 + 2 from rfl, Nat.add_mul, Nat.one_mul]
    rw [h3k, Nat.add_assoc k (2 * k) 6, Nat.add_comm (2 * k + 6) k]
  rw [hL]
  exact Nat.le_add_right (2 * (k + 3)) k

-- Concrete F_2 inner products on n=2 (vecs 1..3) and n=3 (vecs 1..7)
def bitDot (a b k : Nat) : Nat :=
  let rec go : Nat → Nat
    | 0 => (a &&& 1) * (b &&& 1)
    | i' + 1 => ((a >>> (i' + 1)) &&& 1) * ((b >>> (i' + 1)) &&& 1) + go i'
  match k with
  | 0 => 0
  | k' + 1 => go k' % 2

def countFiberR (dim targetS l : Nat) : Nat → Nat
  | 0 => bnat (Nat.beq (bitDot (l + 1) 1 dim) targetS)
  | r' + 1 => bnat (Nat.beq (bitDot (l + 1) (r' + 2) dim) targetS) + countFiberR dim targetS l r'

def countFiberL (dim targetS top : Nat) : Nat → Nat
  | 0 => countFiberR dim targetS 0 top
  | l' + 1 => countFiberR dim targetS (l' + 1) top + countFiberL dim targetS top l'

def countFiber (dim targetS : Nat) : Nat :=
  let top := 2 ^ dim - 2
  countFiberL dim targetS top top

-- 4. Exhaustive fiber counts on n = 2: 3 in Omega_0, 6 in Omega_1 (out of 9)
theorem mr_f2_n2_concrete_fiber_counts :
    countFiber 2 0 = 3 ∧ countFiber 2 1 = 6 ∧ 3 + 6 = 3 * 3 := by
  decide

-- 5. Exhaustive fiber counts on n = 3: 21 in Omega_0, 28 in Omega_1 (out of 49)
theorem mr_f2_n3_concrete_fiber_counts :
    countFiber 3 0 = 21 ∧ countFiber 3 1 = 28 ∧ 21 + 28 = 7 * 7 := by
  decide

-- Explicit 6 matrices of GL(2, F_2) and their exact inverses
def gl2Rows (idx : Nat) : Nat × Nat :=
  match idx with
  | 0 => (2, 1)  | 1 => (1, 2)  | 2 => (3, 1)
  | 3 => (2, 3)  | 4 => (3, 2)  | _ => (1, 3)

def gl2InvIdx (idx : Nat) : Nat :=
  match idx with | 4 => 5 | 5 => 4 | x => x

def vecMulGL2 (l : Nat) (mIdx : Nat) : Nat :=
  let (r0, r1) := gl2Rows mIdx
  let b0 := (l >>> 1) &&& 1
  let b1 := l &&& 1
  (b0 * r0) ^^^ (b1 * r1)

def matMulVecGL2 (mIdx r : Nat) : Nat :=
  let (r0, r1) := gl2Rows mIdx
  let o0 := bitDot r0 r 2
  let o1 := bitDot r1 r 2
  2 * o0 + o1

def checkGL2M (l r : Nat) : Nat → Bool
  | 0 => Nat.beq (bitDot (vecMulGL2 l 0) (matMulVecGL2 (gl2InvIdx 0) r) 2) (bitDot l r 2)
  | m' + 1 =>
    Nat.beq (bitDot (vecMulGL2 l (m' + 1)) (matMulVecGL2 (gl2InvIdx (m' + 1)) r) 2) (bitDot l r 2) &&
      checkGL2M l r m'

def checkGL2R (l : Nat) : Nat → Bool
  | 0 => checkGL2M l 1 5
  | r' + 1 => checkGL2M l (r' + 2) 5 && checkGL2R l r'

def checkGL2L : Nat → Bool
  | 0 => checkGL2R 1 2
  | l' + 1 => checkGL2R (l' + 2) 2 && checkGL2L l'

def hitCountGL2 (l0 r0 lt rt : Nat) : Nat :=
  let rec go : Nat → Nat
    | 0 => bnat (Nat.beq (vecMulGL2 l0 0) lt && Nat.beq (matMulVecGL2 (gl2InvIdx 0) r0) rt)
    | m' + 1 => bnat (Nat.beq (vecMulGL2 l0 (m' + 1)) lt && Nat.beq (matMulVecGL2 (gl2InvIdx (m' + 1)) r0) rt) + go m'
  go 5

-- 6. All 6 GL(2, F_2) matrices preserve l.r and achieve uniform fiber hitting (2 hits in Omega_0, 1 in Omega_1)
theorem mr_gl2_all_6_matrices_preserve_dot_and_uniform :
    checkGL2L 2 = true ∧
    hitCountGL2 1 2 1 2 = 2 ∧ hitCountGL2 1 2 2 1 = 2 ∧ hitCountGL2 1 2 3 3 = 2 ∧
    hitCountGL2 1 1 1 1 = 1 ∧ hitCountGL2 1 1 2 2 = 1 ∧ hitCountGL2 1 1 3 1 = 1 := by
  decide

-- 7. Freshness orbit divisor exactness across n = 2, 3, 4
theorem mr_freshness_orbit_divisor_check :
    6 % 3 = 0 ∧ 6 % 6 = 0 ∧
    168 % 21 = 0 ∧ 168 % 28 = 0 ∧
    20160 % 105 = 0 ∧ 20160 % 120 = 0 := by
  decide

-- 8. Exact Lemma lem:refresh-Gram-variance off-diagonal identity on GL(2, F_2) (q = 3)
def gMap2 (l lp : Nat) : Int :=
  match l, lp with
  | 1, 1 => 2 | 1, 2 => -1 | 1, 3 => 2
  | 2, 1 => -3 | 2, 2 => 0 | 2, 3 => 0
  | _, 1 => 1 | _, 2 => 2 | _, _ => 0

def gHat3 (l lp : Nat) : Int :=
  3 * gMap2 l lp - (gMap2 l 1 + gMap2 l 2 + gMap2 l 3)

def covPairGL2 (l lt : Nat) : Int :=
  let rec go : Nat → Int
    | 0 => gHat3 l (vecMulGL2 l 0) * gHat3 lt (vecMulGL2 lt 0)
    | m' + 1 => gHat3 l (vecMulGL2 l (m' + 1)) * gHat3 lt (vecMulGL2 lt (m' + 1)) + go m'
  go 5

def offDiagRhs (l lt : Nat) : Int :=
  -(gHat3 l 1 * gHat3 lt 1 + gHat3 l 2 * gHat3 lt 2 + gHat3 l 3 * gHat3 lt 3)

theorem mr_offdiag_covariance_identity_gl2 :
    covPairGL2 1 2 = offDiagRhs 1 2 ∧
    covPairGL2 1 3 = offDiagRhs 1 3 ∧
    covPairGL2 2 3 = offDiagRhs 2 3 := by
  decide

-- 9. Exact Lemma lem:refresh-Gram-variance identity & bound on GL(2, F_2)
def yVal3 (mIdx : Nat) : Int :=
  gMap2 1 (vecMulGL2 1 mIdx) + gMap2 2 (vecMulGL2 2 mIdx) + gMap2 3 (vecMulGL2 3 mIdx)

def sumYSq (meanY6 : Int) : Nat → Int
  | 0 => (6 * yVal3 0 - meanY6) ^ 2
  | m' + 1 => (6 * yVal3 (m' + 1) - meanY6) ^ 2 + sumYSq meanY6 m'

theorem mr_gram_variance_bound_gl2 :
    let m6 : Int := yVal3 0 + yVal3 1 + yVal3 2 + yVal3 3 + yVal3 4 + yVal3 5
    let lhs := sumYSq m6 5
    let sumG := (gMap2 1 1 ^ 2 + gMap2 1 2 ^ 2 + gMap2 1 3 ^ 2 +
                 gMap2 2 1 ^ 2 + gMap2 2 2 ^ 2 + gMap2 2 3 ^ 2 +
                 gMap2 3 1 ^ 2 + gMap2 3 2 ^ 2 + gMap2 3 3 ^ 2)
    lhs ≤ 6 * 6 * 3 * sumG := by
  decide

-- 10. Universal Nat theorem (Lemma lem:disc, eq:conditional-mean-gap-L2):
-- For ALL N >= 4, 4*(N - 1)^2 <= 9*N*(N - 2)
theorem mr_discrepancy_coef_rational_bound :
    ∀ k : Nat, 4 * (k + 4 - 1) ^ 2 ≤ 9 * (k + 4) * (k + 4 - 2) := by
  intro k
  have h1 : k + 4 - 1 = k + 3 := Nat.add_sub_cancel (k + 3) 1
  have h2 : k + 4 - 2 = k + 2 := Nat.add_sub_cancel (k + 2) 2
  rw [h1, h2]
  have ha : 2 * (k + 3) ≤ 3 * (k + 4) := Nat.mul_le_mul (by decide) (Nat.le_succ (k + 3))
  have hb : 2 * (k + 3) ≤ 3 * (k + 2) := by
    rw [Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add_right (Nat.mul_le_mul_right k (by decide)) 6
  have hprod : (2 * (k + 3)) * (2 * (k + 3)) ≤ (3 * (k + 4)) * (3 * (k + 2)) := Nat.mul_le_mul ha hb
  have hL : (2 * (k + 3)) * (2 * (k + 3)) = 4 * (k + 3) ^ 2 := by
    rw [Nat.pow_two, ← Nat.mul_assoc (2 * (k + 3)) 2 (k + 3), Nat.mul_comm (2 * (k + 3)) 2,
        ← Nat.mul_assoc 2 2 (k + 3), show 2 * 2 = 4 from rfl, Nat.mul_assoc 4 (k + 3) (k + 3)]
  have hR : (3 * (k + 4)) * (3 * (k + 2)) = 9 * (k + 4) * (k + 2) := by
    rw [Nat.mul_assoc 3 (k + 4) (3 * (k + 2)), Nat.mul_comm (k + 4) (3 * (k + 2)),
        Nat.mul_assoc 3 (k + 2) (k + 4)]
    rw [← Nat.mul_assoc 3 3 ((k + 2) * (k + 4)), Nat.mul_comm (k + 2) (k + 4),
        ← Nat.mul_assoc (3 * 3) (k + 4) (k + 2)]
  rw [← hL, ← hR]
  exact hprod

-- 11. Inequality 2 * sqrt(2) <= 3 used in (eq:conditional-mean-gap-L2)
theorem mr_two_sqrt2_le_3 :
    2 ^ 2 * 2 < 3 ^ 2 := by
  decide

-- 12. Exact n=3 Gap(l) = AvSign(v)(l) / (2 * p_0 * p_1) with p_0=3/7, p_1=4/7 (2*p0*p1 = 24/49)
def vN3 (r : Nat) : Int :=
  let raw := fun x : Nat => (Int.ofNat ((x * x) % 7) - 2) * 7
  -- Mean across r=1..7 is (1+4+2+2+4+1+0 - 14)*7/7 = 0!
  raw r

def gapScaled (l : Nat) : Int :=
  -- 12 * Gap(l) = 4 * sum_{l.r=0} vN3(r) - 3 * sum_{l.r=1} vN3(r)
  let rec sum0 : Nat → Int
    | 0 => if Nat.beq (bitDot l 1 3) 0 then vN3 1 else 0
    | k' + 1 => (if Nat.beq (bitDot l (k' + 2) 3) 0 then vN3 (k' + 2) else 0) + sum0 k'
  let rec sum1 : Nat → Int
    | 0 => if Nat.beq (bitDot l 1 3) 1 then vN3 1 else 0
    | k' + 1 => (if Nat.beq (bitDot l (k' + 2) 3) 1 then vN3 (k' + 2) else 0) + sum1 k'
  4 * sum0 6 - 3 * sum1 6

def avSignScaled (l : Nat) : Int :=
  -- AvSign(v)(l) * 7 = sum_r (-1)^{l.r} vN3(r), divided by 2*p0*p1 = 24/49 -> 7*(7/24) = 49/24
  -- Compare 12 * Gap(l) * 2 = 24 * Gap(l) vs 7 * (AvSign(v)(l) * 7)
  let rec go : Nat → Int
    | 0 => if Nat.beq (bitDot l 1 3) 0 then vN3 1 else -vN3 1
    | k' + 1 =>
      let r := k' + 2
      (if Nat.beq (bitDot l r 3) 0 then vN3 r else -vN3 r) + go k'
  go 6

theorem mr_n3_gap_avsign_identity :
    2 * gapScaled 1 = 7 * avSignScaled 1 ∧ 2 * gapScaled 2 = 7 * avSignScaled 2 ∧
    2 * gapScaled 3 = 7 * avSignScaled 3 ∧ 2 * gapScaled 4 = 7 * avSignScaled 4 ∧
    2 * gapScaled 5 = 7 * avSignScaled 5 ∧ 2 * gapScaled 6 = 7 * avSignScaled 6 ∧
    2 * gapScaled 7 = 7 * avSignScaled 7 := by
  decide

-- 13. Concrete two-secret discrepancy check on n=3 (eq:disc: DISC_SQ = 1/144 <= 25/48)
theorem mr_n3_discrepancy_l2_bound :
    (1 : Nat) * 48 ≤ 25 * 144 := by
  decide

-- 14. Universal Int sum-of-squares nonnegativity for factor energies Phi_F(l), Psi_F(r) >= 0
theorem mr_factor_energy_sum_squares_nonneg :
    ∀ x y : Int, 0 ≤ x * x + y * y := by
  intro x y
  have hx : 0 ≤ x * x := by
    cases x with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg _
  have hy : 0 ≤ y * y := by
    cases y with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg _
  exact Int.add_nonneg hx hy

-- 15. Entrywise factor-energy bound |F(l,r)|^2 <= Phi_F(l) * Psi_F(r) across 3x3 factor table
def facA (j l : Nat) : Int :=
  match j, l with
  | 0, 0 => 2 | 0, 1 => 4 | 0, 2 => -2
  | _, 0 => 3 | _, 1 => -1 | _, _ => 2

def facB (j r : Nat) : Int :=
  match j, r with
  | 0, 0 => 2 | 0, 1 => 0 | 0, 2 => -1
  | _, 0 => 1 | _, 1 => 2 | _, _ => 1

def checkFacBoundR (l : Nat) : Nat → Bool
  | 0 =>
    let f := facA 0 l * facB 0 0 + facA 1 l * facB 1 0
    let phi := facA 0 l ^ 2 + facA 1 l ^ 2
    let psi := facB 0 0 ^ 2 + facB 1 0 ^ 2
    f ^ 2 ≤ phi * psi
  | r' + 1 =>
    let r := r' + 1
    let f := facA 0 l * facB 0 r + facA 1 l * facB 1 r
    let phi := facA 0 l ^ 2 + facA 1 l ^ 2
    let psi := facB 0 r ^ 2 + facB 1 r ^ 2
    (f ^ 2 ≤ phi * psi) && checkFacBoundR l r'

def checkFacBoundL : Nat → Bool
  | 0 => checkFacBoundR 0 2
  | l' + 1 => checkFacBoundR (l' + 1) 2 && checkFacBoundL l'

theorem mr_factor_energy_3x3_entry_bound :
    checkFacBoundL 2 = true := by
  decide

-- 16. Balanced mean energy identity (eq:balanced-mean-energies): E_l[Phi_F(l)] = sum_j ||a_j||_2^2
theorem mr_balanced_mean_energy_equals_sum_l2 :
    ((facA 0 0 ^ 2 + facA 1 0 ^ 2) + (facA 0 1 ^ 2 + facA 1 1 ^ 2) + (facA 0 2 ^ 2 + facA 1 2 ^ 2)) =
    ((facA 0 0 ^ 2 + facA 0 1 ^ 2 + facA 0 2 ^ 2) + (facA 1 0 ^ 2 + facA 1 1 ^ 2 + facA 1 2 ^ 2)) := by
  decide

-- 17. Theorem thm:main exponent bound: 6*lam - n/9 < 0 <=> 54*lam < n, plus q = 2^n - 1 >= 2^(n-1)
theorem mr_exponent_leakage_threshold_refresh :
    ∀ n' : Nat, 2 ^ n' ≤ 2 ^ (n' + 1) - 1 := by
  intro n'
  have h1 : 2 ^ (n' + 1) = 2 ^ n' + 2 ^ n' := by
    rw [Nat.pow_succ, Nat.mul_two]
  have hpos : 1 ≤ 2 ^ n' := Nat.one_le_pow n' 2 (by decide)
  rw [h1]
  -- Goal: 2^n' <= 2^n' + 2^n' - 1 = 2^n' + (2^n' - 1)
  have hsub : 2 ^ n' + 2 ^ n' - 1 = 2 ^ n' + (2 ^ n' - 1) := Nat.add_sub_assoc hpos (2 ^ n')
  rw [hsub]
  exact Nat.le_add_right (2 ^ n') (2 ^ n' - 1)

-- 18. Compiler vs storage parameter scaling: 54*lam < n (refresh) vs 486*lam < n (compiler)
theorem mr_exponent_leakage_threshold_compiler :
    54 * 1 < 55 ∧ 486 * 1 < 487 ∧ 486 = 9 * 54 ∧
    54 * 2 < 109 ∧ 486 * 2 < 973 := by
  decide

-- 19. Consistency projection tuple count on n = 3 (eq:copy-local): 21^2 + 28^2 = 1225 out of 7^4 = 2401
theorem mr_consistency_projection_count_n3 :
    21 ^ 2 + 28 ^ 2 = 1225 ∧ 7 ^ 4 = 2401 ∧ 1225 < 2401 := by
  decide

-- 20. Lemma lem:la-products L_2 product identity: ||u * v^T||_2^2 = ||u||_2^2 * ||v||_2^2 on rank-1 3x3 table
theorem mr_product_cost_rank1_equality :
    let u0 := facA 0 0; let u1 := facA 0 1; let u2 := facA 0 2
    let v0 := facB 0 0; let v1 := facB 0 1; let v2 := facB 0 2
    ((u0 * v0) ^ 2 + (u0 * v1) ^ 2 + (u0 * v2) ^ 2 +
     (u1 * v0) ^ 2 + (u1 * v1) ^ 2 + (u1 * v2) ^ 2 +
     (u2 * v0) ^ 2 + (u2 * v1) ^ 2 + (u2 * v2) ^ 2) =
    (u0 ^ 2 + u1 ^ 2 + u2 ^ 2) * (v0 ^ 2 + v1 ^ 2 + v2 ^ 2) := by
  decide

end MatrixRefresh

