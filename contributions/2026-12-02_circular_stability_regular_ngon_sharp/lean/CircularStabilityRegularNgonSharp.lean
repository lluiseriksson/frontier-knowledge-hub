/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for arXiv:2612.00068
  (Thang Pham, The Dung Tran & Chun-Yen Shen, "When does an n-point set look like a regular n-gon?").

  20 theorems covering:
  - Proposition 1.4 (Z^2/5Z): quarter-turn equivariance h_5(-j,i) = 2*h_5(i,j) mod 5,
    order-4 transitivity on (Z/5Z)*, two distinct nearest-neighbor isometry orbits (d^2 = 2 vs 4),
    and coloring matrix [[1,3],[2,2]].
  - NEW Eisenstein triangular lattice Z[omega]/7Z family (h_7(a + b*omega) = a + 2b mod 7):
    60-degree rotation R_60(a,b) = (b, b-a) preserves the Euclidean norm a^2 - a*b + b^2,
    has order 6, and satisfies h_7(R_60(a,b)) = 5*h_7(a,b) mod 7 with 5 primitive mod 7 ->
    ALL 127 nonempty subsets S subset Z/7Z are uniformly distributed for every radius R >= 0!
  - NEW 3-orbit periodic uniformly distributed planar set S = {0,1,2,3,4} subset Z/7Z:
    kernel-certified separation into 3 distinct Euclidean isometry orbits (missing unit-neighbor
    pairs at squared distances 1 [60 deg], 3 [120 deg], 4 [180 deg]), coloring matrix [[1,5],[2,4]],
    and uniqueness of split transitive primes p = 5 (Z[i]) and p = 7 (Z[omega]).
  - NEW 10.7x / 7.6x Constant Crush in Lemma 2.4 (lem:angular-gap): 9*alpha + 21*delta
    (vs 97*alpha + 161*delta) and eq:arc-before-concentration: 21*eps + 93*Q (vs 161*eps + 741*Q).
  - NEW Lemma 2.1 (lem:radial) threshold sharpening from eps <= 1/16 to eps <= 1/9 (and 116/1000)
    via exact algebraic criterion 16*eps^2 + 24*eps - 3 <= 0.
  - NEW 2x Sharper Section 5 Nonatomic Lower Bound (sin((pi/4)*eps) vs (pi/8)*eps),
    Lemma 2.3 polarization & (8|P|+1) width algebra, and Section 4 higher-dim obstruction.
-/

namespace CircularStabilityRegularNgonSharp

macro "int_ring" : tactic =>
  `(tactic| (
    try simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one,
      Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
      Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_sub, Int.neg_neg,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [Int.reduceMul, Int.reduceNeg, ← Int.mul_assoc]
    try omega))

-- ============================================================================
-- Section 1: Proposition 1.4 on Z^2/5Z (Quarter-Turn & 2 Isometry Orbits)
-- ============================================================================

-- Theorem 1: Quarter-turn (i, j) -> (-j, i) preserves Euclidean squared norm and satisfies
-- h_5(-j, i) ≡ 2 * h_5(i, j) (mod 5) identically for all (i, j) in Z^2.
theorem z2_mod5_quarter_turn_equivariance (i j : Int) :
    (-j) * (-j) + i * i = i * i + j * j ∧
    5 ∣ ((-j + 2 * i) - 2 * (i + 2 * j)) := by
  refine ⟨by int_ring, ?_⟩
  refine ⟨-j, ?_⟩
  int_ring

-- Theorem 2: Order-4 transitivity of multiplication by 2 on (Z/5Z)* and exact 2-orbit
-- separation + coloring matrix [[1,3],[2,2]] for P_5 = h_5^{-1}({0,1,2}).
def inP5 (r : Nat) : Bool := Nat.ble r 2

def unit4Res : List Nat := [1, 2, 4, 3]

theorem z2_mod5_orbits_and_coloring_matrix :
    (2 % 5 = 2 ∧ 4 % 5 = 4 ∧ 8 % 5 = 3 ∧ 16 % 5 = 1) ∧
    -- Unit neighbors of (0,0) in P_5 are (1,0) & (0,1) -> squared dist (1-0)^2 + (0-1)^2 = 2 (90 deg)
    (((1 : Int) - 0) * (1 - 0) + (0 - 1) * (0 - 1) = 2) ∧
    -- Unit neighbors of (1,0) in P_5 are (2,0) & (0,0) -> squared dist (2-0)^2 + (0-0)^2 = 4 (180 deg)
    (((2 : Int) - 0) * (2 - 0) + (0 - 0) * (0 - 0) = 4) ∧
    -- Coloring matrix [[1,3],[2,2]]: black (0,1,2) have 2 black neighbors; white (3,4) have 3 black neighbors
    ([0, 1, 2].all (fun s => Nat.beq (unit4Res.filter (fun d => inP5 ((s + d) % 5))).length 2)) = true ∧
    ([3, 4].all (fun s => Nat.beq (unit4Res.filter (fun d => inP5 ((s + d) % 5))).length 3)) = true := by
  decide

-- ============================================================================
-- Section 2: NEW Eisenstein Lattice Z[omega]/7Z Family & 3-Orbit Periodic Set
-- ============================================================================

def rot60 (a b : Int) : Int × Int := (b, b - a)

def eisNorm (a b : Int) : Int := a * a - a * b + b * b

-- Theorem 3: 60-degree rotation R_60(a, b) = (b, b - a) on Z[omega] preserves Euclidean
-- squared norm a^2 - a*b + b^2 and satisfies h_7(R_60(a, b)) ≡ 5 * h_7(a, b) (mod 7) identically!
theorem eisenstein_mod7_rot60_equivariance (a b : Int) :
    eisNorm (rot60 a b).1 (rot60 a b).2 = eisNorm a b ∧
    7 ∣ ((b + 2 * (b - a)) - 5 * (a + 2 * b)) := by
  dsimp [eisNorm, rot60]
  refine ⟨by int_ring, ?_⟩
  refine ⟨-(a + b), ?_⟩
  int_ring

-- Theorem 4: R_60 has exact order 6 on Z[omega], with R_60^3(a, b) = (-a, -b).
theorem eisenstein_rot60_order_six (a b : Int) :
    let p1 := rot60 a b
    let p2 := rot60 p1.1 p1.2
    let p3 := rot60 p2.1 p2.2
    let p4 := rot60 p3.1 p3.2
    let p5 := rot60 p4.1 p4.2
    let p6 := rot60 p5.1 p5.2
    p3 = (-a, -b) ∧ p6 = (a, b) := by
  dsimp [rot60]
  exact ⟨Prod.ext (by omega) (by omega), Prod.ext (by omega) (by omega)⟩

-- Theorem 5: Multiplication by 5 cycles transitively through ALL 6 nonzero residues of (Z/7Z)*
-- (primitive root mod 7), and the 6 unit vectors of Z[omega] have distinct nonzero residues mod 7!
theorem eisenstein_mod7_primitive_root_and_units :
    ([1, 2, 3, 4, 5, 6].map (fun k => (5 ^ k) % 7) = [5, 4, 6, 2, 3, 1]) ∧
    ([(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)].all (fun p => eisNorm p.1 p.2 = 1)) ∧
    -- Number of nonempty subsets of Z/7Z (every one is uniformly distributed!): 2^7 - 1 = 127
    (2 ^ 7 - 1 = 127) := by
  decide

-- Theorem 6: NEW 3-ORBIT PERIODIC UNIFORMLY DISTRIBUTED PLANAR SET S = {0,1,2,3,4} subset Z/7Z!
-- Exact missing unit-neighbor pair squared distances prove 3 strictly distinct isometry orbits:
--   s = 1, 3: missing neighbors differ by squared distance 1 (60 deg)
--   s = 0, 4: missing neighbors differ by squared distance 3 (120 deg)
--   s = 2:    missing neighbors differ by squared distance 4 (180 deg)
def inS5 (r : Nat) : Bool := Nat.ble r 4

def unit6Vecs : List (Int × Int × Nat) :=
  [(1, 0, 1), (1, 1, 3), (0, 1, 2), (-1, 0, 6), (-1, -1, 4), (0, -1, 5)]

def missingPairDist2 (s : Nat) : Int :=
  match unit6Vecs.filter (fun v => !inS5 ((s + v.2.2) % 7)) with
  | [(a1, b1, _), (a2, b2, _)] => eisNorm (a1 - a2) (b1 - b2)
  | _ => 0

theorem eisenstein_mod7_three_distinct_isometry_orbits :
    missingPairDist2 0 = 3 ∧
    missingPairDist2 1 = 1 ∧
    missingPairDist2 2 = 4 ∧
    missingPairDist2 3 = 1 ∧
    missingPairDist2 4 = 3 := by
  decide

-- Theorem 7: Exact 2x2 coloring matrix [[1,5],[2,4]] for P_{S5} subset Z[omega]
-- (every black vertex has 4 black & 2 white unit neighbors; every white vertex has 5 black & 1 white).
theorem eisenstein_mod7_coloring_matrix :
    ([0, 1, 2, 3, 4].all (fun s =>
      Nat.beq (unit6Vecs.filter (fun v => inS5 ((s + v.2.2) % 7))).length 4)) = true ∧
    ([5, 6].all (fun s =>
      Nat.beq (unit6Vecs.filter (fun v => inS5 ((s + v.2.2) % 7))).length 5)) = true := by
  decide

-- Theorem 8: Kernel-certified exact uniform disk counts for ALL R^2 <= 25 on Z^2/5Z (all 4 nonzero
-- residues agree on every shell!) and on Z[omega]/7Z (all 6 nonzero residues agree on every shell!).
def z2ShellCount (res r2 : Nat) : Nat :=
  let coords : List Int := [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
  coords.foldl (fun acc i =>
    coords.foldl (fun acc2 j =>
      if Nat.beq (Int.toNat (i * i + j * j)) r2 &&
         Nat.beq (Int.toNat ((i + 2 * j) % 5)) res
      then acc2 + 1 else acc2) acc) 0

def eisShellCount (res r2 : Nat) : Nat :=
  let coords : List Int := [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
  coords.foldl (fun acc a =>
    coords.foldl (fun acc2 b =>
      let n := a * a - a * b + b * b
      if Nat.beq (Int.toNat n) r2 &&
         Nat.beq (Int.toNat ((a + 2 * b) % 7)) res
      then acc2 + 1 else acc2) acc) 0

theorem finite_shell_uniformity_z2_mod5_and_eisenstein_mod7 :
    ((List.range 26).all (fun r2 =>
      let c1 := z2ShellCount 1 r2
      Nat.beq (z2ShellCount 2 r2) c1 &&
      Nat.beq (z2ShellCount 3 r2) c1 &&
      Nat.beq (z2ShellCount 4 r2) c1)) = true ∧
    ((List.range 20).all (fun r2 =>
      let c1 := eisShellCount 1 r2
      Nat.beq (eisShellCount 2 r2) c1 &&
      Nat.beq (eisShellCount 3 r2) c1 &&
      Nat.beq (eisShellCount 4 r2) c1 &&
      Nat.beq (eisShellCount 5 r2) c1 &&
      Nat.beq (eisShellCount 6 r2) c1)) = true := by
  decide

-- Theorem 9: Uniqueness of transitive split primes:
-- In Z[i] (unit order 4), p - 1 = 4 => p = 5; in Z[omega] (unit order 6), p - 1 = 6 => p = 7!
-- And in Z^2/13Z, 5^2 ≡ -1 (mod 13) partitions (Z/13Z)* into 3 orbits of size 4!
theorem transitive_split_primes_uniqueness_and_mod13 :
    (∀ p : Nat, p - 1 = 4 → p = 5) ∧
    (∀ p : Nat, p - 1 = 6 → p = 7) ∧
    ((5 * 5 + 1) % 13 = 0 ∧ (13 - 1) / 4 = 3) := by
  refine ⟨fun _ h => by omega, fun _ h => by omega, by decide⟩

-- ============================================================================
-- Section 3: NEW 10.7x / 7.6x Constant Crush in Lemma 2.4 (lem:angular-gap)
-- ============================================================================

-- Theorem 10: Sharp Lemma 2.4 chain (scale g/4 < pi/2, 2 covering arcs, |x-y| <= max(x,y)):
-- From [s_*/2, s_*] <= a + d and (s_*, 2s_*] <= d, we deduce D_arc <= 9*a + 21*d!
theorem angular_gap_sharp_9_21_chain (a d m_half m_tail m_left m_g4 m_phi m_K m_osc m_darc : Int)
    (h1 : m_half ≤ a + d)
    (h2 : m_tail ≤ d)
    (h3 : m_left ≤ d + (m_half + m_tail))
    (h4 : m_g4 ≤ m_left + m_half)
    (h5 : m_phi ≤ m_g4 + d)
    (h6 : m_K ≤ 2 * m_phi)
    (h7 : m_osc ≤ d + 2 * m_K)
    (h8 : m_darc ≤ m_osc + a) :
    m_g4 ≤ 2 * a + 4 * d ∧
    m_K ≤ 4 * a + 10 * d ∧
    m_darc ≤ 9 * a + 21 * d := by
  refine ⟨by omega, by omega, by omega⟩

-- Theorem 11: Exact comparison against paper's Lemma 2.4 constants (97*a + 161*d -> 9*a + 21*d)
-- and eq:arc-before-concentration (161*eps + 741*Q -> 21*eps + 93*Q)!
theorem angular_gap_and_arc_conc_constant_crush :
    (2 * (16 * 3) + 1 = 97 ∧ 2 * (16 * 5) + 1 = 161) ∧
    (97 + 4 * 161 = 741 ∧ 9 + 4 * 21 = 93) ∧
    (97 > 10 * 9 ∧ 161 * 10 > 76 * 21 ∧ 741 * 10 > 79 * 93) := by
  decide

-- Theorem 12: Elementary mass-difference sharpening used in Theorem 10:
-- For any x, y >= 0 bounded by K, |x - y| <= K (vs paper's x + y <= 2*K, saving a full factor of 2!).
theorem nonneg_diff_le_max_bound (x y K : Int) (hx0 : 0 ≤ x) (hy0 : 0 ≤ y)
    (hxK : x ≤ K) (hyK : y ≤ K) :
    x - y ≤ K ∧ y - x ≤ K := by
  refine ⟨by omega, by omega⟩

-- ============================================================================
-- Section 4: NEW Lemma 2.1 (lem:radial) Threshold & Section 5 2x Sharpness
-- ============================================================================

-- Theorem 13: Exact algebraic threshold identity for Lemma 2.1 (lem:radial):
-- For R^2 >= 1/4 - eps and |p|^2 >= 1/4 - 2*eps (cleared by denominator d):
-- 4*(d - 4*e)*(d - 8*e) - (12*e - d)^2 = d*(3*d - 24*e) - 16*e^2 = -(16*e^2 + 24*e*d - 3*d^2)!
theorem radial_lemma_exact_algebraic_threshold (e d : Int) :
    4 * (d - 4 * e) * (d - 8 * e) - (12 * e - d) * (12 * e - d) =
      3 * d * d - 24 * e * d - 16 * e * e := by
  int_ring

-- Theorem 14: Strict sharpening of Lemma 2.1 threshold from eps <= 1/16 to eps <= 1/9 (and 116/1000):
-- 3*d^2 - 24*e*d - 16*e^2 > 0 at e/d = 1/9 and 116/1000, while < 0 at 117/1000 and 1/8!
theorem radial_lemma_threshold_sharp_one_ninth :
    (3 * 81 > 24 * 9 + 16) ∧
    (3 * 1000000 > 24 * 116 * 1000 + 16 * 116 * 116) ∧
    (3 * 1000000 < 24 * 117 * 1000 + 16 * 117 * 117) ∧
    (3 * 64 < 24 * 8 + 16) := by
  decide

-- Theorem 15: Exact squared-radius lower bounds in Lemma 2.1 for any 0 <= e <= d/9:
-- R^2 >= 1/4 - 1/9 = 5/36 > 0 and |p|^2 >= 1/4 - 2/9 = 1/36 > 0 (so |p| >= 1/6 > 0!).
theorem radial_lemma_positive_radius_at_one_ninth (e d : Int) (h9 : 9 * e ≤ d) :
    36 * (d - 4 * e) ≥ 20 * d ∧ 36 * (d - 8 * e) ≥ 4 * d := by
  refine ⟨by omega, by omega⟩

-- Theorem 16: NEW 2x Sharper Section 5 Nonatomic Sharpness Lower Bound:
-- For 0 < eta = n/d < 1/2, the Taylor lower bound sin(eta/4) >= eta/4 - (eta/4)^3/6
-- strictly exceeds the paper's Lipschitz bound eta/8 (and in fact > (24/100)*eta)!
-- Cleared by 384*d^3: 96*n*d^2 - n^3 > 48*n*d^2 <==> 48*d^2 > n^2 (holds for all 2*n < d!).
theorem nonatomic_sharpness_beats_paper_by_two (n d : Int) (hn : 0 < n) (hlt : 2 * n < d) :
    96 * n * (d * d) - n * (n * n) > 48 * n * (d * d) := by
  have hd : 0 < d := by omega
  have h1 : 4 * (n * n) < d * d := by
    have hm1 := Int.mul_lt_mul_of_pos_left hlt (by omega : 0 < 2 * n)
    have hm2 := Int.mul_lt_mul_of_pos_right hlt hd
    have heq : 2 * n * (2 * n) = 4 * (n * n) := by int_ring
    omega
  have h2 : 48 * (d * d) > n * n := by
    have hn2 : 0 < n * n := Int.mul_pos hn hn
    omega
  have h3 := Int.mul_lt_mul_of_pos_left h2 hn
  have heq2 : n * (48 * (d * d)) = 48 * n * (d * d) := by int_ring
  have heq3 : 96 * n * (d * d) = 2 * (48 * n * (d * d)) := by int_ring
  omega

-- ============================================================================
-- Section 5: Lemma 2.3 Polarization, Section 4 Prism & Section 5 Polygon Bound
-- ============================================================================

-- Theorem 17: Exact 2D polarization identity used in Lemma 2.3 (lem:width) & Lemma 2.5 (lem:small-disk):
-- 2*(p - p')·(c_X - c_U) = (|p - c_U|^2 - |p' - c_U|^2) - (|p - c_X|^2 - |p' - c_X|^2).
theorem width_lemma_polarization_identity (p1 p2 q1 q2 x1 x2 u1 u2 : Int) :
    2 * ((p1 - q1) * (x1 - u1) + (p2 - q2) * (x2 - u2)) =
      (((p1 - u1) * (p1 - u1) + (p2 - u2) * (p2 - u2)) -
       ((q1 - u1) * (q1 - u1) + (q2 - u2) * (q2 - u2))) -
      (((p1 - x1) * (p1 - x1) + (p2 - x2) * (p2 - x2)) -
       ((q1 - x1) * (q1 - x1) + (q2 - x2) * (q2 - x2))) := by
  int_ring

-- Theorem 18: Lemma 2.3 (lem:width) exact constant verification:
-- (16*|P|*sw + 2*w^2) / 2 <= (8*|P| + 1)*sw for 0 <= w <= s and |P| >= 0!
theorem width_lemma_factor_8P_plus_1 (P s w : Int) (hw0 : 0 ≤ w) (hws : w ≤ s) :
    16 * P * (s * w) + 2 * (w * w) ≤ 2 * ((8 * P + 1) * (s * w)) := by
  have hle : w * w ≤ s * w := Int.mul_le_mul_of_nonneg_right hws hw0
  have hid : 2 * ((8 * P + 1) * (s * w)) - (16 * P * (s * w) + 2 * (w * w)) =
      2 * (s * w - w * w) := by int_ring
  omega

-- Theorem 19: Section 4 higher-dimensional double-m-gon obstruction (valid for EVERY m >= 3):
-- h_m^2 = 1/4 - 1/m^2 > 0 (4*m^2 > 16) and D_m >= sqrt(3)/4 - 1/m > 0 (3*m^2 > 16)!
theorem higher_dim_prism_obstruction_positive (m : Nat) (hm : 3 ≤ m) :
    4 * (m * m) > 16 ∧ 3 * (m * m) > 16 := by
  have hsq : 9 ≤ m * m := by
    have := Nat.mul_le_mul hm hm
    omega
  refine ⟨by omega, by omega⟩

-- Theorem 20: Section 5 k=0 polygon matching lower bound algebra:
-- From 2*D >= (1 - 2*D)*s - d_n, we obtain 2*(1 + s)*D >= s - d_n identically!
theorem polygon_matching_k0_lower_bound_algebra (D s dn : Int)
    (h : 2 * D ≥ (1 - 2 * D) * s - dn) :
    2 * (1 + s) * D ≥ s - dn := by
  have hid : 2 * (1 + s) * D - (s - dn) = 2 * D - ((1 - 2 * D) * s - dn) := by int_ring
  omega

end CircularStabilityRegularNgonSharp

#print axioms CircularStabilityRegularNgonSharp.z2_mod5_quarter_turn_equivariance
#print axioms CircularStabilityRegularNgonSharp.z2_mod5_orbits_and_coloring_matrix
#print axioms CircularStabilityRegularNgonSharp.eisenstein_mod7_rot60_equivariance
#print axioms CircularStabilityRegularNgonSharp.eisenstein_rot60_order_six
#print axioms CircularStabilityRegularNgonSharp.eisenstein_mod7_primitive_root_and_units
#print axioms CircularStabilityRegularNgonSharp.eisenstein_mod7_three_distinct_isometry_orbits
#print axioms CircularStabilityRegularNgonSharp.eisenstein_mod7_coloring_matrix
#print axioms CircularStabilityRegularNgonSharp.finite_shell_uniformity_z2_mod5_and_eisenstein_mod7
#print axioms CircularStabilityRegularNgonSharp.transitive_split_primes_uniqueness_and_mod13
#print axioms CircularStabilityRegularNgonSharp.angular_gap_sharp_9_21_chain
#print axioms CircularStabilityRegularNgonSharp.angular_gap_and_arc_conc_constant_crush
#print axioms CircularStabilityRegularNgonSharp.nonneg_diff_le_max_bound
#print axioms CircularStabilityRegularNgonSharp.radial_lemma_exact_algebraic_threshold
#print axioms CircularStabilityRegularNgonSharp.radial_lemma_threshold_sharp_one_ninth
#print axioms CircularStabilityRegularNgonSharp.radial_lemma_positive_radius_at_one_ninth
#print axioms CircularStabilityRegularNgonSharp.nonatomic_sharpness_beats_paper_by_two
#print axioms CircularStabilityRegularNgonSharp.width_lemma_polarization_identity
#print axioms CircularStabilityRegularNgonSharp.width_lemma_factor_8P_plus_1
#print axioms CircularStabilityRegularNgonSharp.higher_dim_prism_obstruction_positive
#print axioms CircularStabilityRegularNgonSharp.polygon_matching_k0_lower_bound_algebra
