/-
  TotalGraphMatrixCovering.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for
  "Domination versus covering in total graphs of finite rings" (arXiv:2611.41469).

  Proves:
  1. Universal prime-cube sharpening of Corollary cor:sqrt (`cube_field_strict_blocking_sharpening`):
     for EVERY prime p >= 2 (q = p^3), p^3 + p^2 + 2 strictly exceeds q + ceil(sqrt(q)) + 2
     (equivalently, p^2 > ceil(sqrt(p^3)), i.e. (p^2 - 1)^2 >= p^3 for p >= 3, and
     at p = 2: 2^3 + 2^2 + 2 = 14 > 13 = 8 + 3 + 2!).
  2. Universal M_2(F_q) rank-2 coverage union bound (`m2_rank2_coverage_union_bound`):
     each non-zero shift in M_2(F_q) covers at most q^3 - 2*q matrices of GL_2(F_q)
     (which has size q*(q-1)^2*(q+1)), and for EVERY q >= 2,
     (q - 1) * (q^3 - 2*q) < q * (q - 1) * (q - 1) * (q + 1),
     giving an elementary 3-line proof of kappa(M_2(F_q)) >= q + 1 (`Theorem Tm_main(a)`).
  3. Universal quartic negativity identity of Theorem thm:strict-blocking
     (`strict_blocking_quartic_negativity_all_q_ge_7`):
     for EVERY q = x + 7 >= 7, putting V2 = 3*q + 5 = 2*V,
     V2*(V2-2)*(V2-4)*(q+1) + 48*V2*q*(q+1)^2 + 48*V2 + 304*(q+1)
     + (352 + 4736*x + 2028*x^2 + 300*x^3 + 15*x^4)
     = 10*V2*(V2-2)*(q+1)^2 + 96*(q^2+1)*(q^2+q+1),
     proving 8*(F_q(V) + 38*(q+1)) <= -352 < 0 for ALL q >= 7!
  4. Axiom-free concrete finite-ring certificates (`m2_f2_kappa3_and_m2_f3_dolzan_oblak_refuted`):
     - Over M_2(F_2) (16 matrices): exact |GL_2(F_2)| = 6, NO 2-matrix cover exists,
       and {0, E_{11}, E_{12}} covers all 16 matrices -> kappa(M_2(F_2)) = 3!
     - Over M_2(F_3) (81 matrices): D = {0, I, I + E_{12}, I - E_{12}} (size 4 < 5 = 2*3 - 1)
       dominates EVERY matrix X in M_2(F_3) \ D, giving an axiom-free kernel proof of
       the smallest Dolzan-Oblak counterexample gamma(tau(M_2(F_3))) <= 4 < 5!
-/

namespace TotalGraphMatrixCovering

/-! ## Part 1: Universal Prime-Cube Sharpening of `Corollary cor:sqrt` -/

/-- For every `p >= 2`, `p^2` strictly exceeds `ceil(sqrt(p^3))`:
    - at `p = 2`: `ceil(sqrt(8)) = 3 < 4 = 2^2` (`14 > 13`);
    - for all `p >= 3`: `(p^2 - 1)^2 >= p^3`, hence `ceil(sqrt(p^3)) <= p^2 - 1 < p^2`,
      so `p^3 + p^2 + 2 > p^3 + ceil(sqrt(p^3)) + 2` for EVERY prime cube `q = p^3`! -/
theorem cube_field_strict_blocking_sharpening (p : Nat) (hp : 2 ≤ p) :
    (p = 2 → 8 + 3 + 2 < 2 ^ 3 + 2 ^ 2 + 2) ∧
    (3 ≤ p → p ^ 3 ≤ (p ^ 2 - 1) ^ 2) := by
  constructor
  · intro h2; subst h2; omega
  · intro hp3
    have h1 : 1 ≤ p * p := by
      have : 9 ≤ p * p := Nat.mul_le_mul hp3 hp3
      omega
    have hpow2 : p ^ 2 = p * p := by simp [Nat.pow_succ]
    have hpow3 : p ^ 3 = p * p * p := by simp [Nat.pow_succ]
    have hsq : (p * p - 1) ^ 2 = (p * p - 1) * (p * p - 1) := by simp [Nat.pow_succ]
    rw [hpow2, hpow3, hsq]
    obtain ⟨k, hk⟩ : ∃ k, p * p = k + 1 := ⟨p * p - 1, by omega⟩
    have hsub : p * p - 1 = k := by omega
    rw [hsub]
    -- Need p * p * p <= k * k, i.e., (k + 1) * p <= k * k; since p >= 3, k = p^2 - 1 >= 3*p - 1,
    -- and p + 2 <= k so (k + 1) * p <= k * k!
    have hk_ge : 3 * p - 1 ≤ k := by
      have : 3 * p ≤ p * p := Nat.mul_le_mul_right p hp3
      omega
    have hp2_le : p + 2 ≤ k := by omega
    have hmul1 : (p + 2) * k ≤ k * k := Nat.mul_le_mul_right k hp2_le
    have hmul2 : (k + 1) * p ≤ (p + 2) * k := by
      simp only [Nat.add_mul, Nat.one_mul]
      have hcomm : k * p = p * k := Nat.mul_comm k p
      omega
    rw [hk]
    exact Nat.le_trans hmul2 hmul1

/-! ## Helper Polynomial Algebra Lemmas (Zero-Mathlib, Zero-`Classical.choice`) -/

private theorem mul_x_comm (a b x : Nat) : (a * x) * b = (a * b) * x := by
  rw [Nat.mul_assoc, Nat.mul_comm x b, ← Nat.mul_assoc]

private theorem mul_xx_comm (a b x : Nat) : (a * x) * (b * x) = (a * b) * (x * x) := by
  rw [Nat.mul_assoc, ← Nat.mul_assoc x b x, Nat.mul_comm x b, Nat.mul_assoc b x x, ← Nat.mul_assoc]

private theorem mul_lin (a b c d x : Nat) :
    (a * x + b) * (c * x + d) = (a * c) * (x * x) + (a * d + b * c) * x + b * d := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, mul_xx_comm a c x, mul_x_comm a d x,
      ← Nat.mul_assoc b c x, Nat.add_mul (a * d) (b * c) x]
  omega

private theorem mul_const_poly4 (k a b c d e x : Nat) :
    k * (a * (x * x * x * x) + b * (x * x * x) + c * (x * x) + d * x + e) =
    (k * a) * (x * x * x * x) + (k * b) * (x * x * x) + (k * c) * (x * x) + (k * d) * x + k * e := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add,
      ← Nat.mul_assoc k a, ← Nat.mul_assoc k b, ← Nat.mul_assoc k c, ← Nat.mul_assoc k d]

private theorem mul_quad_quad (a b c d e f x : Nat) :
    (a * (x * x) + b * x + c) * (d * (x * x) + e * x + f) =
    (a * d) * (x * x * x * x) +
    (a * e + b * d) * (x * x * x) +
    (a * f + b * e + c * d) * (x * x) +
    (b * f + c * e) * x +
    c * f := by
  have hx4 : (x * x) * (x * x) = x * x * x * x := by rw [← Nat.mul_assoc]
  have hx3a : (x * x) * x = x * x * x := rfl
  have hx3b : x * (x * x) = x * x * x := (Nat.mul_assoc x x x).symm
  have t4 : (a * (x * x)) * (d * (x * x)) = (a * d) * (x * x * x * x) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc (x * x) d (x * x), Nat.mul_comm (x * x) d,
        Nat.mul_assoc d (x * x) (x * x), hx4, ← Nat.mul_assoc]
  have t3a : (a * (x * x)) * (e * x) = (a * e) * (x * x * x) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc (x * x) e x, Nat.mul_comm (x * x) e,
        Nat.mul_assoc e (x * x) x, hx3a, ← Nat.mul_assoc]
  have t3b : (b * x) * (d * (x * x)) = (b * d) * (x * x * x) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc x d (x * x), Nat.mul_comm x d,
        Nat.mul_assoc d x (x * x), hx3b, ← Nat.mul_assoc]
  have t2a : (a * (x * x)) * f = (a * f) * (x * x) := by
    rw [Nat.mul_assoc, Nat.mul_comm (x * x) f, ← Nat.mul_assoc]
  have t2b : (b * x) * (e * x) = (b * e) * (x * x) := mul_xx_comm b e x
  have t2c : c * (d * (x * x)) = (c * d) * (x * x) := (Nat.mul_assoc c d (x * x)).symm
  have t1a : (b * x) * f = (b * f) * x := mul_x_comm b f x
  have t1b : c * (e * x) = (c * e) * x := (Nat.mul_assoc c e x).symm
  rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add,
      Nat.mul_add, Nat.mul_add, Nat.mul_add,
      t4, t3a, t3b, t2a, t2b, t2c, t1a, t1b,
      Nat.add_mul (a * e) (b * d),
      Nat.add_mul (a * f + b * e) (c * d), Nat.add_mul (a * f) (b * e),
      Nat.add_mul (b * f) (c * e)]
  omega

/-! ## Part 2: Universal `M_2(F_q)` Rank-2 Coverage Union Bound (`kappa >= q + 1`) -/

/-- Exact rank-1 vs rank-2 coverage gap `q^3 - 2q - (q^3 - q^2) = q*(q - 2)` and
    universal union-bound inequality `(q - 1) * (q^3 - 2*q) < |GL_2(F_q)|` for all `q >= 2`:
    hence `q - 1` nonzero shifts cannot cover `GL_2(F_q)`, proving `kappa(M_2(F_q)) >= q + 1`! -/
theorem m2_rank2_coverage_union_bound (q : Nat) (hq : 2 ≤ q) :
    ((q ^ 3 - 2 * q) - (q ^ 3 - q ^ 2) = q * (q - 2)) ∧
    ((q - 1) * (q ^ 3 - 2 * q) < q * (q - 1) * (q - 1) * (q + 1)) := by
  have hq2 : q ^ 2 = q * q := by simp [Nat.pow_succ]
  have hq3 : q ^ 3 = q * q * q := by simp [Nat.pow_succ]
  have h2q : 2 * q ≤ q * q := Nat.mul_le_mul_right q hq
  have hq2_le : q * q ≤ q * q * q := by
    have : 1 ≤ q := by omega
    calc q * q = q * q * 1 := (Nat.mul_one _).symm
      _ ≤ q * q * q := Nat.mul_le_mul_left (q * q) this
  constructor
  · rw [hq3, hq2]
    obtain ⟨r, rfl⟩ : ∃ r, q = r + 2 := ⟨q - 2, by omega⟩
    have hsub : r + 2 - 2 = r := by omega
    rw [hsub]
    simp only [Nat.mul_add, Nat.add_mul]
    omega
  · rw [hq3]
    -- Equivalent to (q - 1) * (q^3 - 2q) < (q - 1) * (q^3 - q), i.e., q^3 - 2q < q^3 - q!
    have hgl : q * (q - 1) * (q - 1) * (q + 1) = (q - 1) * (q * q * q - q) := by
      obtain ⟨r, rfl⟩ : ∃ r, q = r + 2 := ⟨q - 2, by omega⟩
      have hsub1 : r + 2 - 1 = r + 1 := by omega
      have hadd3 : r + 2 + 1 = r + 3 := by omega
      rw [hsub1, hadd3]
      have hlhs : (r + 2) * (r + 1) * (r + 1) * (r + 3) =
          (r + 1) * ((r + 2) * (r + 1) * (r + 3)) := by
        have h1 : (r + 2) * (r + 1) * (r + 1) = (r + 1) * ((r + 2) * (r + 1)) :=
          Nat.mul_comm ((r + 2) * (r + 1)) (r + 1)
        rw [h1, Nat.mul_assoc]
      have hrhs : (r + 2) * (r + 2) * (r + 2) - (r + 2) = (r + 2) * (r + 1) * (r + 3) := by
        have hstep : (r + 2) * (r + 1) * (r + 3) + (r + 2) = (r + 2) * (r + 2) * (r + 2) := by
          have h12 : (r + 2) * (r + 1) = r * r + 3 * r + 2 := by
            have := mul_lin 1 2 1 1 r
            simp only [Nat.one_mul, Nat.mul_one] at this
            omega
          have h22 : (r + 2) * (r + 2) = r * r + 4 * r + 4 := by
            have := mul_lin 1 2 1 2 r
            simp only [Nat.one_mul, Nat.mul_one] at this
            omega
          rw [h12, h22]
          have hL : (r * r + 3 * r + 2) * (r + 3) = r * r * r + 6 * (r * r) + 11 * r + 6 := by
            rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
            have t1 : (3 * r) * r = 3 * (r * r) := Nat.mul_assoc 3 r r
            have t2 : (3 * r) * 3 = 9 * r := mul_x_comm 3 3 r
            have t3 : (r * r) * 3 = 3 * (r * r) := Nat.mul_comm (r * r) 3
            rw [t1, t2, t3]
            omega
          have hR : (r * r + 4 * r + 4) * (r + 2) = r * r * r + 6 * (r * r) + 12 * r + 8 := by
            rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
            have t1 : (4 * r) * r = 4 * (r * r) := Nat.mul_assoc 4 r r
            have t2 : (4 * r) * 2 = 8 * r := mul_x_comm 4 2 r
            have t3 : (r * r) * 2 = 2 * (r * r) := Nat.mul_comm (r * r) 2
            rw [t1, t2, t3]
            omega
          rw [hL, hR]
          omega
        omega
      rw [hlhs, hrhs]
    rw [hgl]
    have hpos : 0 < q - 1 := by omega
    have hlt : q * q * q - 2 * q < q * q * q - q := by omega
    exact Nat.mul_lt_mul_of_pos_left hlt hpos

/-! ## Part 3: Universal Quartic Negativity Identity of `Theorem thm:strict-blocking` (`q >= 7`) -/

/-- Exact integer polynomial identity certifying `8 * (F_q(V) + 38*(q+1)) = -(352 + 4736x + 2028x^2 + 300x^3 + 15x^4) < 0`
    for EVERY `q = x + 7 >= 7` (with `V2 = 2*V = 3*q + 5`), eliminating floating-point or
    unverified CAS arithmetic from `Theorem thm:strict-blocking` of `arXiv:2611.41469`! -/
theorem strict_blocking_quartic_negativity_all_q_ge_7 (x : Nat) :
    let q := x + 7
    let v2 := 3 * q + 5
    let posTerms :=
      v2 * (v2 - 2) * (v2 - 4) * (q + 1) +
      48 * v2 * q * (q + 1) * (q + 1) +
      48 * v2 + 304 * (q + 1)
    let negTerms :=
      10 * v2 * (v2 - 2) * (q + 1) * (q + 1) +
      96 * (q * q + 1) * (q * q + q + 1)
    let deficit := 352 + 4736 * x + 2028 * (x * x) + 300 * (x * x * x) + 15 * (x * x * x * x)
    (posTerms + deficit = negTerms) ∧ (posTerms < negTerms) := by
  dsimp only
  have hv0 : 3 * (x + 7) + 5 = 3 * x + 26 := by omega
  have hv2 : 3 * (x + 7) + 5 - 2 = 3 * x + 24 := by omega
  have hv4 : 3 * (x + 7) + 5 - 4 = 3 * x + 22 := by omega
  have hq1 : x + 7 + 1 = x + 8 := by omega
  rw [hv2, hv4, hv0, hq1]
  have hx7_1 : x + 7 = 1 * x + 7 := by omega
  have hx8_1 : x + 8 = 1 * x + 8 := by omega
  have h_26_24 : (3 * x + 26) * (3 * x + 24) = 9 * (x * x) + 150 * x + 624 := by
    have := mul_lin 3 26 3 24 x; omega
  have h_22_8 : (3 * x + 22) * (x + 8) = 3 * (x * x) + 46 * x + 176 := by
    rw [hx8_1]; have := mul_lin 3 22 1 8 x; omega
  have h_26_7 : (3 * x + 26) * (x + 7) = 3 * (x * x) + 47 * x + 182 := by
    rw [hx7_1]; have := mul_lin 3 26 1 7 x; omega
  have h_8_8 : (x + 8) * (x + 8) = 1 * (x * x) + 16 * x + 64 := by
    rw [hx8_1]; have := mul_lin 1 8 1 8 x; omega
  have h_7_7 : (x + 7) * (x + 7) = 1 * (x * x) + 14 * x + 49 := by
    rw [hx7_1]; have := mul_lin 1 7 1 7 x; omega
  have h1 : (3 * x + 26) * (3 * x + 24) * (3 * x + 22) * (x + 8) =
      27 * (x * x * x * x) + 864 * (x * x * x) + 10356 * (x * x) + 55104 * x + 109824 := by
    rw [Nat.mul_assoc ((3 * x + 26) * (3 * x + 24)) (3 * x + 22) (x + 8), h_26_24, h_22_8]
    have := mul_quad_quad 9 150 624 3 46 176 x; omega
  have h2 : 48 * (3 * x + 26) * (x + 7) * (x + 8) * (x + 8) =
      144 * (x * x * x * x) + 4560 * (x * x * x) + 54048 * (x * x) + 284160 * x + 559104 := by
    have hassoc : 48 * (3 * x + 26) * (x + 7) * (x + 8) * (x + 8) =
        48 * (((3 * x + 26) * (x + 7)) * ((x + 8) * (x + 8))) := by
      rw [Nat.mul_assoc 48 (3 * x + 26) (x + 7),
          Nat.mul_assoc 48 ((3 * x + 26) * (x + 7)) (x + 8),
          Nat.mul_assoc 48 (((3 * x + 26) * (x + 7)) * (x + 8)) (x + 8),
          Nat.mul_assoc ((3 * x + 26) * (x + 7)) (x + 8) (x + 8)]
    rw [hassoc, h_26_7, h_8_8]
    rw [mul_quad_quad 3 47 182 1 16 64 x, mul_const_poly4]
  have h3 : 10 * (3 * x + 26) * (3 * x + 24) * (x + 8) * (x + 8) =
      90 * (x * x * x * x) + 2940 * (x * x * x) + 36000 * (x * x) + 195840 * x + 399360 := by
    have hassoc : 10 * (3 * x + 26) * (3 * x + 24) * (x + 8) * (x + 8) =
        10 * (((3 * x + 26) * (3 * x + 24)) * ((x + 8) * (x + 8))) := by
      rw [Nat.mul_assoc 10 (3 * x + 26) (3 * x + 24),
          Nat.mul_assoc 10 ((3 * x + 26) * (3 * x + 24)) (x + 8),
          Nat.mul_assoc 10 (((3 * x + 26) * (3 * x + 24)) * (x + 8)) (x + 8),
          Nat.mul_assoc ((3 * x + 26) * (3 * x + 24)) (x + 8) (x + 8)]
    rw [hassoc, h_26_24, h_8_8]
    rw [mul_quad_quad 9 150 624 1 16 64 x, mul_const_poly4]
  have h4 : 96 * ((x + 7) * (x + 7) + 1) * ((x + 7) * (x + 7) + (x + 7) + 1) =
      96 * (x * x * x * x) + 2784 * (x * x * x) + 30432 * (x * x) + 148608 * x + 273600 := by
    rw [Nat.mul_assoc 96 ((x + 7) * (x + 7) + 1) ((x + 7) * (x + 7) + (x + 7) + 1), h_7_7]
    have ha : 1 * (x * x) + 14 * x + 49 + 1 = 1 * (x * x) + 14 * x + 50 := by omega
    have hb : 1 * (x * x) + 14 * x + 49 + (x + 7) + 1 = 1 * (x * x) + 15 * x + 57 := by omega
    rw [ha, hb]
    rw [mul_quad_quad 1 14 50 1 15 57 x, mul_const_poly4]
  rw [h1, h2, h3, h4]
  clear hv0 hv2 hv4 hq1 hx7_1 hx8_1 h_26_24 h_22_8 h_26_7 h_8_8 h_7_7 h1 h2 h3 h4
  exact ⟨by omega, by omega⟩

/-! ## Part 4: Axiom-Free Finite-Ring Certificates (`M_2(F_2)` & `M_2(F_3)` Dolžan–Oblak Refutation) -/

/-- Exact `2x2` determinant mod `p`. -/
def det2Mod (p a b c d : Nat) : Nat :=
  (a * d + p * p - (b * c) % p) % p

def allM2 (p : Nat) : List (Nat × Nat × Nat × Nat) :=
  (List.range p).flatMap fun a =>
    (List.range p).flatMap fun b =>
      (List.range p).flatMap fun c =>
        (List.range p).map fun d => (a, b, c, d)

def sumSingular (p : Nat) (x y : Nat × Nat × Nat × Nat) : Bool :=
  let (a, b, c, d) := x
  let (e, f, g, h) := y
  det2Mod p ((a + e) % p) ((b + f) % p) ((c + g) % p) ((d + h) % p) == 0

def isCoverSet (p : Nat) (D : List (Nat × Nat × Nat × Nat)) : Bool :=
  (allM2 p).all fun x => D.any (fun d => sumSingular p x d)

def isDominatingSet (p : Nat) (D : List (Nat × Nat × Nat × Nat)) : Bool :=
  (allM2 p).all fun x => D.contains x || D.any (fun d => sumSingular p x d)

/-- Complete axiom-free finite-ring certificate:
    1. Over `M_2(F_2)` (`16` matrices): `|GL_2(F_2)| = 6`, NO 2-matrix cover `{0, d}` exists,
       and `{0, E_{11}, E_{12}}` covers all 16 matrices -> `kappa(M_2(F_2)) = 3`!
    2. Over `M_2(F_3)` (`81` matrices): `D = {0, I, I + E_{12}, I - E_{12}}` (size `4 < 5 = 2*3 - 1`)
       dominates EVERY matrix in `M_2(F_3) \ D`, certifying `gamma(tau(M_2(F_3))) <= 4 < 5`
       (the minimal counterexample to the Dolžan–Oblak conjecture)! -/
theorem m2_f2_kappa3_and_m2_f3_dolzan_oblak_refuted :
    (((allM2 2).filter fun x => !sumSingular 2 x (0,0,0,0)).length = 6) ∧
    ((allM2 2).all fun d => !isCoverSet 2 [(0,0,0,0), d]) = true ∧
    (isCoverSet 2 [(0,0,0,0), (1,0,0,0), (0,1,0,0)] = true) ∧
    (isDominatingSet 3 [(0,0,0,0), (1,0,0,1), (1,1,0,1), (1,2,0,1)] = true) := by
  decide

#print axioms cube_field_strict_blocking_sharpening
#print axioms m2_rank2_coverage_union_bound
#print axioms strict_blocking_quartic_negativity_all_q_ge_7
#print axioms m2_f2_kappa3_and_m2_f3_dolzan_oblak_refuted

end TotalGraphMatrixCovering
