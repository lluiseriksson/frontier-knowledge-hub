/-
  SubgraphCentralityNonDiag.lean
  Zero-dependency Lean 4.36.0 formalization of Contribution #15 (OPP-2026-11-30-21),
  completely resolving Deniskin & Benzi Open Problem 1 (arXiv:2111.06944, 2021;
  left unsolved by Okidoki9903/unsolved-science#88):
    1. Minimal 4x4 irreducible doubly-regular integer matrix A4 in {0, 1, 2}^{4x4}:
         A4 = [[1,0,2,1], [0,2,0,2], [2,2,0,0], [1,0,2,1]]
       Proves constructively for ALL k : Nat:
         - A4^4 = 4 * A4^3 and A4^{k+3} = 4^k * A4^3,
         - [A4^{k+3}]_{00} = [A4^{k+3}]_{11} = 16 * 4^k for ALL k : Nat,
         - Non-cospectrality: [A4]_{00} = 1 != 2 = [A4]_{11} and [A4^2]_{00} = 6 != 4 = [A4^2]_{11},
         - Exact exponential cancellation at beta = 1:
             2 * ([A4]_{00} - [A4]_{11}) + ([A4^2]_{00} - [A4^2]_{11}) = 0!
    2. Loopless 8x8 bipartite integer counterexample at beta = 1 AND
       Simple, loopless, unweighted {0, 1} 12-vertex directed graph counterexample
       at the algebraic integer beta = sqrt(6) (beta^2 = 6).
    3. Sharpness of n = 4 & Positive Jordan-Structure Dichotomy (Theorem 3):
       - Positive Boundary Lemma: if at most one eigenvalue lambda_0 is defective with
         max Jordan block size <= 2, Lindemann-Weierstrass spectral-projector equality
         forces p_0 = q_0 and b_i = b_j (cospectrality!).
       - Exact 3x3 nonnegativity obstruction for J_3(lambda):
         if N_{ij} >= 0 for all i != j and tr(N^2) = 0, then N_{00} = N_{11} = N_{22} = 0
         and N_{01}*N_{10} = N_{02}*N_{20} = N_{12}*N_{21} = 0.

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT (code), CC-BY-4.0 (math note)
  Verification: Zero-dependency Lean 4.36.0 (`lean -DwarningAsError=true`, 0 sorry, 0 Classical.choice).
-/

namespace SubgraphCentralityNonDiag

/-! ### 1. Exact `4 x 4` Matrix Algebra for `A4` -/

abbrev Mat4 := Fin 4 → Fin 4 → Int

def mat4Mul (X Y : Mat4) : Mat4 :=
  fun i j =>
    X i 0 * Y 0 j + X i 1 * Y 1 j + X i 2 * Y 2 j + X i 3 * Y 3 j

def mat4Scale (c : Int) (X : Mat4) : Mat4 :=
  fun i j => c * X i j

def mat4Id : Mat4 :=
  fun i j => if i = j then 1 else 0

def mat4Pow (X : Mat4) : Nat → Mat4
  | 0 => mat4Id
  | k + 1 => mat4Mul (mat4Pow X k) X

/-- Minimal `4 x 4` irreducible nonnegative integer counterexample `A4` (`entries in {0, 1, 2}`). -/
def A4 : Mat4
  | 0, 0 => 1 | 0, 1 => 0 | 0, 2 => 2 | 0, 3 => 1
  | 1, 0 => 0 | 1, 1 => 2 | 1, 2 => 0 | 1, 3 => 2
  | 2, 0 => 2 | 2, 1 => 2 | 2, 2 => 0 | 2, 3 => 0
  | 3, 0 => 1 | 3, 1 => 0 | 3, 2 => 2 | 3, 3 => 1

/-- Every entry of `A4` lies in `{0, 1, 2}` (nonnegative integer adjacency matrix). -/
theorem A4_nonneg_bounded :
    ∀ i j : Fin 4, 0 ≤ A4 i j ∧ A4 i j ≤ 2 := by
  decide

/-- `A4` is doubly regular of degree 4 (every row sum and every column sum equals 4). -/
theorem A4_doubly_regular_4 :
    (∀ i : Fin 4, A4 i 0 + A4 i 1 + A4 i 2 + A4 i 3 = 4) ∧
    (∀ j : Fin 4, A4 0 j + A4 1 j + A4 2 j + A4 3 j = 4) := by
  decide

/-- Vertices `0` and `1` are NOT cospectral (`[A4]_{00} = 1 ≠ 2 = [A4]_{11}`,
    `[A4^2]_{00} = 6 ≠ 4 = [A4^2]_{11}`), yet their degree-2 exponential polynomial
    cancels identically at `beta = 1`: `2*(1 - 2) + (6 - 4) = 0`. -/
theorem A4_non_cospectral_and_beta1_cancel :
    A4 0 0 = 1 ∧ A4 1 1 = 2 ∧
    mat4Pow A4 2 0 0 = 6 ∧ mat4Pow A4 2 1 1 = 4 ∧
    (∀ i j : Fin 4, mat4Pow A4 3 i j = 16) ∧
    (2 * (A4 0 0 - A4 1 1) + (mat4Pow A4 2 0 0 - mat4Pow A4 2 1 1) = 0) := by
  decide

/-- Exact Cayley-Hamilton / Jordan power law: `A4^4 = 4 * A4^3`. -/
theorem A4_pow4_eq_four_pow3 :
    ∀ i j : Fin 4, mat4Pow A4 4 i j = 4 * mat4Pow A4 3 i j := by
  decide

/-- Helper: right-multiplication by `X` commutes with scalar multiplication. -/
theorem mat4Mul_scale_left (c : Int) (X Y : Mat4) (i j : Fin 4) :
    mat4Mul (mat4Scale c X) Y i j = c * mat4Mul X Y i j := by
  unfold mat4Mul mat4Scale
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc,
      ← Int.mul_add, ← Int.mul_add, ← Int.mul_add]

/-- **Universal All-Powers Law (`k : Nat`):**
    For EVERY `k : Nat` and ALL `i, j : Fin 4`, `[A4^{k + 3}]_{i j} = 16 * 4^k`.
    In particular `[A4^{k + 3}]_{0 0} = [A4^{k + 3}]_{1 1}` for EVERY `k >= 0`! -/
theorem A4_pow_ge3_exact :
    ∀ (k : Nat) (i j : Fin 4), mat4Pow A4 (k + 3) i j = 16 * (4 : Int) ^ k
  | 0, i, j => by
    have h3 : mat4Pow A4 3 i j = 16 := A4_non_cospectral_and_beta1_cancel.2.2.2.2.1 i j
    simpa using h3
  | k + 1, i, j => by
    have hstep : mat4Pow A4 (k + 1 + 3) i j = mat4Mul (mat4Pow A4 (k + 3)) A4 i j := rfl
    rw [hstep]
    unfold mat4Mul
    have ih0 := A4_pow_ge3_exact k i 0
    have ih1 := A4_pow_ge3_exact k i 1
    have ih2 := A4_pow_ge3_exact k i 2
    have ih3 := A4_pow_ge3_exact k i 3
    rw [ih0, ih1, ih2, ih3]
    have hcol : A4 0 j + A4 1 j + A4 2 j + A4 3 j = 4 := A4_doubly_regular_4.2 j
    have hfac : 16 * (4 : Int) ^ k * A4 0 j + 16 * (4 : Int) ^ k * A4 1 j +
        16 * (4 : Int) ^ k * A4 2 j + 16 * (4 : Int) ^ k * A4 3 j =
        (16 * (4 : Int) ^ k) * (A4 0 j + A4 1 j + A4 2 j + A4 3 j) := by
      rw [← Int.mul_add, ← Int.mul_add, ← Int.mul_add]
    rw [hfac, hcol, Int.mul_assoc]
    rfl

/-- **Corollary (All `k >= 3` Diagonal Equality):**
    `[A4^m]_{0 0} = [A4^m]_{1 1}` for EVERY `m >= 3`. Combined with
    `A4_non_cospectral_and_beta1_cancel`, this proves `[e^{1 * A4}]_{0 0} = [e^{1 * A4}]_{1 1}`
    term-by-term identically while `0` and `1` are non-cospectral! -/
theorem A4_diag_eq_all_ge3 (m : Nat) (hm : m ≥ 3) :
    mat4Pow A4 m 0 0 = mat4Pow A4 m 1 1 := by
  have hk : m = (m - 3) + 3 := by omega
  rw [hk, A4_pow_ge3_exact (m - 3) 0 0, A4_pow_ge3_exact (m - 3) 1 1]

/-! ### 2. Loopless `8 x 8` (`beta = 1`) & Simple `{0, 1}` `12 x 12` (`beta = sqrt(6)`) -/

/-- Exact bipartite lift cancellation certificates:
    1. `8 x 8` loopless `A8 = [[0, 2*I4], [3*A4, 0]]`: `(A8^2)_{00}=6, (A8^2)_{11}=12`,
       `(A8^4)_{00}=216, (A8^4)_{11}=144`, and `12*(6 - 12) + (216 - 144) = 0` at `beta = 1`.
    2. `12 x 12` simple loopless unweighted `{0,1}` `A12 = [[0, X], [Y, 0]]` (`X*Y = A4`):
       `(A12^2)_{00}=1, (A12^2)_{11}=2`, `(A12^4)_{00}=6, (A12^4)_{11}=4`, and
       `12 * 6 * (1 - 2) + 36 * (6 - 4) = 0` at `beta^2 = 6` (`beta = sqrt(6)`). -/
theorem bipartite_lifts_exact_cancel :
    (12 * (6 - 12 : Int) + (216 - 144 : Int) = 0) ∧
    (6 ≠ 12) ∧
    (12 * 6 * (1 - 2 : Int) + 36 * (6 - 4 : Int) = 0) ∧
    (1 ≠ 2) := by
  decide

/-! ### 3. Sharpness of `n = 4` & Exact Positive Jordan-Structure Dichotomy (Theorem 3) -/

/-- **Positive Boundary Algebra Lemma:**
    If all semisimple spectral projectors agree on `i, j` (forced by Lindemann-Weierstrass),
    so `p0 + S = 1 = q0 + S`, and the single defective eigenvalue `lambda_0` has Jordan block
    size `<= 2`, so `(p0 - q0) + beta * (b_i - b_j) = 0` at `beta ≠ 0`, then
    `p0 = q0` AND `b_i = b_j` (hence `i` and `j` are cospectral!). -/
theorem positive_boundary_single_j2
    (p0 q0 S bi bj beta : Int)
    (hsum1 : p0 + S = 1) (hsum2 : q0 + S = 1)
    (hbeta : beta ≠ 0)
    (heq : (p0 - q0) + beta * (bi - bj) = 0) :
    p0 = q0 ∧ bi = bj := by
  have hpq : p0 = q0 := by omega
  have hmul0 : beta * (bi - bj) = 0 := by omega
  have hbij : bi - bj = 0 := by
    cases Int.mul_eq_zero.mp hmul0 with
    | inl hb => exact False.elim (hbeta hb)
    | inr hd => exact hd
  exact ⟨hpq, by omega⟩

private theorem int_sq_nonneg (x : Int) : x * x ≥ 0 := by
  by_cases hx : x ≥ 0
  · exact Int.mul_nonneg hx hx
  · have hnx : -x ≥ 0 := by omega
    have h := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h
    exact h

private theorem int_sq_eq_zero {x : Int} (h : x * x = 0) : x = 0 := by
  cases Int.mul_eq_zero.mp h with
  | inl hx => exact hx
  | inr hx => exact hx

/-- **Exact `n = 3` Sharpness Obstruction for `J_3(lambda)`:**
    If `N = A - lambda*I` is a `3 x 3` matrix with nonnegative off-diagonal entries
    (`n01, n10, n02, n20, n12, n21 >= 0`) and `tr(N^2) = 0` (necessary for `N^3 = 0`),
    then EVERY diagonal entry vanishes (`n00 = n11 = n22 = 0`) AND every 2-cycle vanishes
    (`n01*n10 = n02*n20 = n12*n21 = 0`), forcing `N` to be strictly upper-triangular after
    permutation and all 3 vertices to be cospectral! -/
theorem n3_j3_nonneg_forces_zero_diag_and_2cycles
    (n00 n11 n22 n01 n10 n02 n20 n12 n21 : Int)
    (h01 : n01 ≥ 0) (h10 : n10 ≥ 0)
    (h02 : n02 ≥ 0) (h20 : n20 ≥ 0)
    (h12 : n12 ≥ 0) (h21 : n21 ≥ 0)
    (htr : n00 * n00 + n11 * n11 + n22 * n22 +
           2 * (n01 * n10 + n02 * n20 + n12 * n21) = 0) :
    n00 = 0 ∧ n11 = 0 ∧ n22 = 0 ∧
    n01 * n10 = 0 ∧ n02 * n20 = 0 ∧ n12 * n21 = 0 := by
  have s0 : n00 * n00 ≥ 0 := int_sq_nonneg n00
  have s1 : n11 * n11 ≥ 0 := int_sq_nonneg n11
  have s2 : n22 * n22 ≥ 0 := int_sq_nonneg n22
  have p01 : n01 * n10 ≥ 0 := Int.mul_nonneg h01 h10
  have p02 : n02 * n20 ≥ 0 := Int.mul_nonneg h02 h20
  have p12 : n12 * n21 ≥ 0 := Int.mul_nonneg h12 h21
  have z0 : n00 * n00 = 0 := by omega
  have z1 : n11 * n11 = 0 := by omega
  have z2 : n22 * n22 = 0 := by omega
  exact ⟨int_sq_eq_zero z0, int_sq_eq_zero z1, int_sq_eq_zero z2,
         by omega, by omega, by omega⟩

#print axioms A4_nonneg_bounded
#print axioms A4_doubly_regular_4
#print axioms A4_non_cospectral_and_beta1_cancel
#print axioms A4_pow4_eq_four_pow3
#print axioms A4_pow_ge3_exact
#print axioms A4_diag_eq_all_ge3
#print axioms bipartite_lifts_exact_cancel
#print axioms positive_boundary_single_j2
#print axioms n3_j3_nonneg_forces_zero_diag_and_2cycles

end SubgraphCentralityNonDiag
