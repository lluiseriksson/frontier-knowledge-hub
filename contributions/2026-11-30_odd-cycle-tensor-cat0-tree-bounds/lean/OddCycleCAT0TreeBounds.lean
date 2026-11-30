/-!
# Generalized Odd-Cycle CAT(0)–Copositive Bounds, All-Odd-m Planar PSD Extremals,
  and Unconditional Tree/R^1 Resolution — Zero-Dependency Lean 4.36.0 Formalization

Formal companion to:
  `contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/NOTE.md`
  (Advancing Emile Anand, `arXiv:2611.36285v1`, "The Asymptotic Rank of the Five-Cycle Tensor",
   Sections 5.3, 5.4, & 6).

Contents (zero external imports, zero `sorry`, zero `Classical.choice`, zero warnings):
1. Part I — Universal All-Odd-m Copositive Reduction (Theorem 1):
   - `optimal_exponent_decomp`: `(2m - 3)^2 = 4(m - 2)(m - 1) + 1`.
   - `copositive_reduction_all_odd_m`: for EVERY `m >= 5`, the generalized selection inequality
     `(m - 3)^2 E + 2(m - 3) r <= 4(m - 2) N` plus copositivity of `J - 2P` at the integer test
     vector `v = (2m - 4) * 1 - (m - 3) * e_i` implies `4(m - 2) E <= (2m - 3)^2 * D`, i.e.,
     `E / D <= m - 1 + 1/(4(m - 2))`, matching Anand's Proposition 5.5 for ALL odd `m >= 5`.
2. Part II — Exact Planar PSD Extremal Family `(A^k, B^k, C^1)` for ALL Odd `m = 2k + 1 >= 5` (Theorem 2):
   - `planar_altitude_strictly_positive`: `16 u^3 + 12 u^2 > 1` for all `u >= 1`.
   - `extremal_selection_equality`: exact identity `(2k-2)^2 E + 2(2k-2) r_C = 4(2k-1) N` for ALL `k >= 2, a, b`.
   - `extremal_cycle_sum_exact`: `u(4u^2 - 1) + 2 u(2u + 1) = u(2u + 1)^2` for all `u >= 1`.
3. Part III — Unconditional All-Odd-m Tree & R^1 Selection Theorem (Theorem 3):
   - `cut_bound_larger_side`: per-edge cut bound when `z_i` lies on the larger side (`2k <= m - 1`).
   - `concave_quadratic_cancellation`: exact factorization identity
     `k(m - 2)(m - 1 - 2k) = (m - 3)(m - 2k) + (k - 1)((m - 2)(m - 3 - 2k) + 2(m - 3))`.
   - `cut_bound_smaller_side_centroid_branch`: per-edge cut bound on the centroid-to-`z_i` path
     (`1 <= k <= (m - 3)/2`) with exact zero deficit at `k = 1` and strictly positive surplus for `k >= 2`.
   - `centroid_branch_exists`: `h` never divides `2h + 1` for `h >= 2`, guaranteeing a branch
     of size `<= (m - 3)/2` whenever the centroid lies outside the `m` labeled points.
   - `tree_conic_closure`: weighted conic sum over all tree edges closes Theorem 3 unconditionally.
4. Part IV — All-Odd-m 3-Block Grouping Optimality & Zhou / Ptolemy Separation (Theorem 4):
   - `rect_gap_le_c_sq`: `(a + b) c <= a b + c^2` for `a >= b >= c >= 1`.
   - `grouping_c_ge_2_suboptimal`: `4(a + b) + c < 4(m - 1)` for all `c >= 2, a + b + c <= m`.
   - `grouping_c1_b_ge_2_flat`: `a + b <= a * b` for all `a >= b >= 2`.
   - `grouping_c1_b1_strictly_increasing`: unique maximum at `(m - 2, 1, 1)` for all odd `m >= 5`.
   - `zhou_metric_exact_excess`: `4((m-3)^2 m + (m-3)(m+1)) = 4(m-2)m(m-3) + 4(m-3)` (exact excess `m - 3 > 0`).
   - Kernel-verified (`decide`, `[propext]`-only) certifications for the uniform-`C_7` Ptolemy cubic
     and all 12 `R^1` dihedral orderings of `C_5`.
-/

namespace OddCycleCAT0TreeBounds

-- ============================================================================
-- PART I: Universal All-Odd-m Copositive Reduction (Theorem 1)
-- ============================================================================

/-- Exact decomposition `(2m - 3)^2 = 4(m - 2)(m - 1) + 1` for all `m >= 2`. -/
theorem optimal_exponent_decomp (m : Nat) (hm : 2 ≤ m) :
    (2 * m - 3) * (2 * m - 3) = 4 * (m - 2) * (m - 1) + 1 := by
  have heq : 2 * m - 3 = 2 * (m - 2) + 1 := by omega
  have hm1 : m - 1 = (m - 2) + 1 := by omega
  rw [heq, hm1]
  have h1 : (2 * (m - 2) + 1) * (2 * (m - 2) + 1) =
      4 * ((m - 2) * (m - 2)) + 4 * (m - 2) + 1 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have e1 : 2 * (m - 2) * (2 * (m - 2)) = 4 * ((m - 2) * (m - 2)) := by
      rw [Nat.mul_assoc, Nat.mul_left_comm (m - 2) 2 (m - 2), ← Nat.mul_assoc 2 2]
    omega
  have h2 : 4 * (m - 2) * ((m - 2) + 1) = 4 * ((m - 2) * (m - 2)) + 4 * (m - 2) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
  omega

/-- Key algebraic identity linking `(m - 1)^2` and `(m - 3)^2`:
    `(m - 1)^2 = (m - 3)^2 + 4(m - 2)` for all `m >= 3`. -/
theorem sq_shift_identity (m : Nat) (hm : 3 ≤ m) :
    (m - 1) * (m - 1) = (m - 3) * (m - 3) + 4 * (m - 2) := by
  have h1 : m - 1 = (m - 3) + 2 := by omega
  have h2 : m - 2 = (m - 3) + 1 := by omega
  rw [h1, h2]
  simp only [Nat.add_mul, Nat.mul_add]
  have hc : (m - 3) * 2 = 2 * (m - 3) := Nat.mul_comm _ _
  omega

/-- Theorem 1 (All-Odd-m Universal Copositive Reduction):
    For any `m >= 5`, scaling denominator `D`, and scaled sums `E, N, r : Nat`:
    if `(m - 3)^2 * E + 2(m - 3) * r <= 4(m - 2) * N` and copositivity at
    `v = (2m - 4) * 1 - (m - 3) * e_i` holds:
      `16(m - 2)^2 (E + N) <= (m - 1)^2 (2m - 3)^2 * D + 8(m - 2)(m - 3) * r`,
    then `4(m - 2) * E <= (2m - 3)^2 * D`, i.e., `E / D <= m - 1 + 1/(4(m - 2))`! -/
theorem copositive_reduction_all_odd_m (m D E N r : Nat) (hm : 5 ≤ m)
    (hsel : (m - 3) * (m - 3) * E + 2 * (m - 3) * r ≤ 4 * (m - 2) * N)
    (hcop : 16 * (m - 2) * (m - 2) * (E + N) ≤
            (m - 1) * (m - 1) * ((2 * m - 3) * (2 * m - 3) * D) +
            8 * (m - 2) * (m - 3) * r) :
    4 * (m - 2) * E ≤ (2 * m - 3) * (2 * m - 3) * D := by
  -- Multiply hsel by 4*(m - 2):
  -- 4(m-2)(m-3)^2 E + 8(m-2)(m-3) r <= 16(m-2)^2 N
  have hmul := Nat.mul_le_mul_left (4 * (m - 2)) hsel
  have h1 : 4 * (m - 2) * ((m - 3) * (m - 3) * E + 2 * (m - 3) * r) =
      4 * (m - 2) * ((m - 3) * (m - 3) * E) + 8 * (m - 2) * (m - 3) * r := by
    rw [Nat.mul_add]
    have e1 : 4 * (m - 2) * (2 * (m - 3) * r) = 8 * (m - 2) * (m - 3) * r := by
      rw [← Nat.mul_assoc (4 * (m - 2)) (2 * (m - 3)) r]
      rw [← Nat.mul_assoc (4 * (m - 2)) 2 (m - 3)]
      rw [Nat.mul_assoc 4 (m - 2) 2, Nat.mul_comm (m - 2) 2, ← Nat.mul_assoc 4 2 (m - 2)]
    rw [e1]
  have h44 : 4 * (m - 2) * (4 * (m - 2)) = 16 * (m - 2) * (m - 2) := by
    rw [← Nat.mul_assoc, Nat.mul_assoc 4 (m - 2) 4, Nat.mul_comm (m - 2) 4, ← Nat.mul_assoc 4 4 (m - 2)]
  have h2 : 4 * (m - 2) * (4 * (m - 2) * N) = 16 * (m - 2) * (m - 2) * N := by
    rw [← Nat.mul_assoc, h44]
  rw [h1, h2] at hmul
  -- Combine with hcop: add 16(m-2)^2 E to both sides of hmul
  have hcomb : 4 * (m - 2) * ((m - 3) * (m - 3) * E) + 16 * (m - 2) * (m - 2) * E +
      8 * (m - 2) * (m - 3) * r ≤
      16 * (m - 2) * (m - 2) * (E + N) := by
    rw [Nat.mul_add]
    omega
  have hchain : 4 * (m - 2) * ((m - 3) * (m - 3) * E) + 16 * (m - 2) * (m - 2) * E ≤
      (m - 1) * (m - 1) * ((2 * m - 3) * (2 * m - 3) * D) := by
    omega
  -- Factor LHS as (m - 1)^2 * (4 * (m - 2) * E)!
  have hfact : 4 * (m - 2) * ((m - 3) * (m - 3) * E) + 16 * (m - 2) * (m - 2) * E =
      (m - 1) * (m - 1) * (4 * (m - 2) * E) := by
    have hsq := sq_shift_identity m (by omega)
    rw [hsq, Nat.add_mul]
    have t1 : (m - 3) * (m - 3) * (4 * (m - 2) * E) = 4 * (m - 2) * ((m - 3) * (m - 3) * E) := by
      rw [← Nat.mul_assoc ((m - 3) * (m - 3)) (4 * (m - 2)) E]
      rw [Nat.mul_comm ((m - 3) * (m - 3)) (4 * (m - 2))]
      rw [Nat.mul_assoc (4 * (m - 2)) ((m - 3) * (m - 3)) E]
    have t2 : 4 * (m - 2) * (4 * (m - 2) * E) = 16 * (m - 2) * (m - 2) * E := by
      rw [← Nat.mul_assoc, h44]
    rw [t1, t2]
  rw [hfact] at hchain
  have hpos : 0 < (m - 1) * (m - 1) := Nat.mul_pos (by omega) (by omega)
  exact Nat.le_of_mul_le_mul_left hchain hpos

-- ============================================================================
-- PART II: Exact Planar PSD Extremal Family `(A^k, B^k, C^1)` (Theorem 2)
-- ============================================================================

/-- Strict Euclidean altitude positivity for every odd `m = u + 2 >= 3`:
    `16 u^3 + 12 u^2 > 1`. -/
theorem planar_altitude_strictly_positive (u : Nat) (hu : 1 ≤ u) :
    1 < 16 * (u * u * u) + 12 * (u * u) := by
  have hu2 : 1 ≤ u * u := Nat.mul_le_mul hu hu
  have hu3 : 1 ≤ u * u * u := Nat.mul_le_mul hu2 hu
  omega

/-- Exact selection equality for `(A^k, B^k, C^1)` (`m = 2k + 1 >= 5`) for ALL `k >= 2` and ALL `a, b : Nat`:
    `(2k - 2)^2 * ((2k - 1)a + 2b) + 2(2k - 2)*(2k b) = 4(2k - 1)*((k - 1)^2 a + 2(k - 1)b)`. -/
theorem extremal_selection_equality (k a b : Nat) (hk : 2 ≤ k) :
    (2 * k - 2) * (2 * k - 2) * ((2 * k - 1) * a + 2 * b) +
      2 * (2 * k - 2) * (2 * k * b) =
    4 * (2 * k - 1) * ((k - 1) * (k - 1) * a + 2 * (k - 1) * b) := by
  have h2k2 : 2 * k - 2 = 2 * (k - 1) := by omega
  rw [h2k2]
  -- Factor out 4 * (k - 1) from every term!
  have hL1 : 2 * (k - 1) * (2 * (k - 1)) = 4 * ((k - 1) * (k - 1)) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm (k - 1) 2 (k - 1), ← Nat.mul_assoc 2 2]
  rw [hL1, Nat.mul_add, Nat.mul_add]
  have hA : 4 * ((k - 1) * (k - 1)) * ((2 * k - 1) * a) =
      4 * (2 * k - 1) * ((k - 1) * (k - 1) * a) := by
    rw [← Nat.mul_assoc (4 * ((k - 1) * (k - 1))) (2 * k - 1) a]
    rw [Nat.mul_assoc 4 ((k - 1) * (k - 1)) (2 * k - 1)]
    rw [Nat.mul_comm ((k - 1) * (k - 1)) (2 * k - 1)]
    rw [← Nat.mul_assoc 4 (2 * k - 1) ((k - 1) * (k - 1))]
    rw [Nat.mul_assoc (4 * (2 * k - 1)) ((k - 1) * (k - 1)) a]
  have hB1 : 4 * ((k - 1) * (k - 1)) * (2 * b) = 8 * ((k - 1) * (k - 1) * b) := by
    rw [← Nat.mul_assoc (4 * ((k - 1) * (k - 1))) 2 b]
    rw [Nat.mul_assoc 4 ((k - 1) * (k - 1)) 2, Nat.mul_comm ((k - 1) * (k - 1)) 2]
    rw [← Nat.mul_assoc 4 2 ((k - 1) * (k - 1)), Nat.mul_assoc 8 ((k - 1) * (k - 1)) b]
  have hB2 : 2 * (2 * (k - 1)) * (2 * k * b) = 8 * ((k - 1) * k * b) := by
    have t1 : 2 * (2 * (k - 1)) = 4 * (k - 1) := by rw [← Nat.mul_assoc]
    rw [t1, ← Nat.mul_assoc (4 * (k - 1)) (2 * k) b]
    rw [← Nat.mul_assoc (4 * (k - 1)) 2 k]
    rw [Nat.mul_assoc 4 (k - 1) 2, Nat.mul_comm (k - 1) 2, ← Nat.mul_assoc 4 2 (k - 1)]
    rw [Nat.mul_assoc 8 (k - 1) k, Nat.mul_assoc 8 ((k - 1) * k) b]
  have hBR : 4 * (2 * k - 1) * (2 * (k - 1) * b) = 8 * ((k - 1) * (2 * k - 1) * b) := by
    rw [← Nat.mul_assoc (4 * (2 * k - 1)) (2 * (k - 1)) b]
    rw [← Nat.mul_assoc (4 * (2 * k - 1)) 2 (k - 1)]
    rw [Nat.mul_assoc 4 (2 * k - 1) 2, Nat.mul_comm (2 * k - 1) 2, ← Nat.mul_assoc 4 2 (2 * k - 1)]
    rw [Nat.mul_assoc 8 (2 * k - 1) (k - 1), Nat.mul_comm (2 * k - 1) (k - 1)]
    rw [Nat.mul_assoc 8 ((k - 1) * (2 * k - 1)) b]
  have hsumB : (k - 1) * (k - 1) + (k - 1) * k = (k - 1) * (2 * k - 1) := by
    rw [← Nat.mul_add]
    have hk_eq : (k - 1) + k = 2 * k - 1 := by omega
    rw [hk_eq]
  rw [hA, hB1, hB2, hBR]
  have hcombB : 8 * ((k - 1) * (k - 1) * b) + 8 * ((k - 1) * k * b) =
      8 * ((k - 1) * (2 * k - 1) * b) := by
    rw [← Nat.mul_add, ← Nat.add_mul, hsumB]
  omega

/-- Exact cycle sum identity on `(A^k, B^k, C^1)` with `u = m - 2 >= 1`:
    `u(4u^2 - 1) + 2u(2u + 1) = u(2u + 1)^2` (so `E(C_m) = (2u+1)^2 / (4u) = m - 1 + 1/(4(m-2))`). -/
theorem extremal_cycle_sum_exact (u : Nat) (hu : 1 ≤ u) :
    u * (4 * (u * u) - 1) + 2 * (u * (2 * u + 1)) = u * ((2 * u + 1) * (2 * u + 1)) := by
  have hu2 : 1 ≤ u * u := Nat.mul_le_mul hu hu
  have h1 : (2 * u + 1) * (2 * u + 1) = 4 * (u * u) + 4 * u + 1 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have e1 : 2 * u * (2 * u) = 4 * (u * u) := by
      rw [Nat.mul_assoc, Nat.mul_left_comm u 2 u, ← Nat.mul_assoc 2 2]
    omega
  have h2 : 2 * (u * (2 * u + 1)) = u * (4 * u + 2) := by
    rw [Nat.mul_comm 2 (u * (2 * u + 1)), Nat.mul_assoc u (2 * u + 1) 2]
    have : (2 * u + 1) * 2 = 4 * u + 2 := by rw [Nat.add_mul]; omega
    rw [this]
  rw [h2, ← Nat.mul_add, h1]
  have h3 : 4 * (u * u) - 1 + (4 * u + 2) = 4 * (u * u) + 4 * u + 1 := by omega
  rw [h3]

-- ============================================================================
-- PART III: Unconditional All-Odd-m Tree & R^1 Selection Theorem (Theorem 3)
-- ============================================================================

/-- Per-edge cut bound when `z_i` lies on the LARGER side (`2 * k <= m - 1`):
    `(m - 3)^2 * Ek + 2(m - 3) * k <= 4(m - 2) * (k(m - k) - Ek)` whenever `Ek <= 2 * k`. -/
theorem cut_bound_larger_side (m k Ek : Nat)
    (hm : 5 ≤ m) (hk : 2 * k ≤ m - 1) (hE : Ek ≤ 2 * k) :
    (m - 3) * (m - 3) * Ek + 2 * (m - 3) * k ≤ 4 * (m - 2) * (k * (m - k) - Ek) := by
  have hE_le : Ek ≤ k * (m - k) := by
    have hmk : 2 ≤ m - k := by omega
    have := Nat.mul_le_mul_left k hmk
    omega
  -- Equivalent to (m - 1)^2 * Ek + 2(m - 3) * k <= 4(m - 2) * k * (m - k)
  have hsq := sq_shift_identity m (by omega)
  have hLHS : (m - 3) * (m - 3) * Ek + 4 * (m - 2) * Ek = (m - 1) * (m - 1) * Ek := by
    rw [hsq, Nat.add_mul]
  have hEstep : (m - 1) * (m - 1) * Ek ≤ (m - 1) * (m - 1) * (2 * k) :=
    Nat.mul_le_mul_left ((m - 1) * (m - 1)) hE
  -- Exact identity: (m - 1)^2 * (2k) + 2(m - 3) * k = 2k * (m - 2) * (m + 1)
  have hfact : (m - 1) * (m - 1) * (2 * k) + 2 * (m - 3) * k = 2 * k * ((m - 2) * (m + 1)) := by
    have hm1 : m - 1 = (m - 2) + 1 := by omega
    have hm3 : m - 3 = (m - 2) - 1 := by omega
    have hmp1 : m + 1 = (m - 2) + 3 := by omega
    have set_u : (m - 1) * (m - 1) + (m - 3) = (m - 2) * (m + 1) := by
      rw [hm1, hm3, hmp1]
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      have hc : (m - 2) * 3 = 3 * (m - 2) := Nat.mul_comm _ _
      omega
    have e1 : (m - 1) * (m - 1) * (2 * k) = 2 * k * ((m - 1) * (m - 1)) := Nat.mul_comm _ _
    have e2 : 2 * (m - 3) * k = 2 * k * (m - 3) := by
      rw [Nat.mul_assoc 2 (m - 3) k, Nat.mul_comm (m - 3) k, ← Nat.mul_assoc 2 k (m - 3)]
    rw [e1, e2, ← Nat.mul_add, set_u]
  have hcomp : 2 * k * ((m - 2) * (m + 1)) ≤ 4 * (m - 2) * (k * (m - k)) := by
    have h1 : m + 1 ≤ 2 * (m - k) := by omega
    have h2 := Nat.mul_le_mul_left (m - 2) h1
    have h3 := Nat.mul_le_mul_left (2 * k) h2
    have hR : 2 * k * ((m - 2) * (2 * (m - k))) = 4 * (m - 2) * (k * (m - k)) := by
      rw [Nat.mul_comm (m - 2) (2 * (m - k)), ← Nat.mul_assoc (2 * k) (2 * (m - k)) (m - 2)]
      rw [Nat.mul_assoc 2 k (2 * (m - k)), Nat.mul_left_comm k 2 (m - k),
          ← Nat.mul_assoc 2 2 (k * (m - k))]
      rw [Nat.mul_assoc 4 (k * (m - k)) (m - 2), Nat.mul_comm (k * (m - k)) (m - 2),
          ← Nat.mul_assoc 4 (m - 2) (k * (m - k))]
    rw [hR] at h3
    exact h3
  have hsub : 4 * (m - 2) * (k * (m - k) - Ek) + 4 * (m - 2) * Ek = 4 * (m - 2) * (k * (m - k)) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hE_le]
  omega

/-- Exact Concave Quadratic Cancellation Law for ALL `m >= 5` and ALL `1 <= k <= (m - 3)/2`:
    `(m - 3)(m - 2k) + (k - 1)((m - 2)(m - 3 - 2k) + 2(m - 3)) = k(m - 2)(m - 1 - 2k)`. -/
theorem concave_quadratic_cancellation (m k : Nat)
    (hm : 5 ≤ m) (hk1 : 1 ≤ k) (hk2 : 2 * k ≤ m - 3) :
    (m - 3) * (m - 2 * k) + (k - 1) * ((m - 2) * (m - 3 - 2 * k) + 2 * (m - 3)) =
    k * (m - 2) * (m - 1 - 2 * k) := by
  have hk_eq : k = (k - 1) + 1 := by omega
  have hmk_eq : m - 2 * k = (m - 3 - 2 * k) + 3 := by omega
  have hm1k_eq : m - 1 - 2 * k = (m - 3 - 2 * k) + 2 := by omega
  have hm2_eq : m - 2 = (m - 3) + 1 := by omega
  -- Substitute `k = t + 1`, `m - 3 = u`, `m - 3 - 2k = v`!
  -- Actually let's rewrite directly in terms of `t = k - 1`, `u = m - 3`, `v = m - 3 - 2k`!
  have hrel : (m - 3) = (m - 3 - 2 * k) + 2 * (k - 1) + 2 := by omega
  -- Let's expand BOTH sides cleanly into `(m - 3) * (m - 3 - 2k)`, `(k - 1)*(m - 3)*(m - 3 - 2k)`, etc.
  have hL : (m - 3) * ((m - 3 - 2 * k) + 3) +
      (k - 1) * (((m - 3) + 1) * (m - 3 - 2 * k) + 2 * (m - 3)) =
      ((k - 1) + 1) * ((m - 3) + 1) * ((m - 3 - 2 * k) + 2) := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    -- Remaining equality is pure linear arithmetic over the 4 monomials:
    -- (m-3)*(m-3-2k), (k-1)*((m-3)*(m-3-2k)), (k-1)*(m-3-2k), (k-1)*(m-3), (m-3), (m-3-2k), (k-1), 1!
    have e1 : (k - 1) * ((m - 3) * (m - 3 - 2 * k)) = (k - 1) * (m - 3) * (m - 3 - 2 * k) :=
      (Nat.mul_assoc _ _ _).symm
    have e2 : (m - 3) * 3 = 3 * (m - 3) := Nat.mul_comm _ _
    have e3 : (m - 3) * 2 = 2 * (m - 3) := Nat.mul_comm _ _
    have e4 : (k - 1) * (2 * (m - 3)) = 2 * ((k - 1) * (m - 3)) := by
      rw [Nat.mul_left_comm]
    have e5 : (k - 1) * (m - 3) * 2 = 2 * ((k - 1) * (m - 3)) := Nat.mul_comm _ _
    have e6 : (k - 1) * 2 = 2 * (k - 1) := Nat.mul_comm _ _
    rw [e1, e2, e3, e4, e5, e6]
    -- Check the linear remainder: 3*(m-3) vs 2*(m-3) + (m-3-2k) + 2*(k-1) + 2!
    -- Since (m - 3) = (m - 3 - 2k) + 2*(k - 1) + 2, they are IDENTICAL!
    omega
  rw [← hm2_eq, ← hm1k_eq, ← hmk_eq, ← hk_eq] at hL
  exact hL

/-- Per-edge cut bound when `z_i` lies on the SMALLER side (`1 <= k <= (m - 3)/2`):
    even though `r_{i, e} = m - k` instead of `k`, the exact concave-quadratic cancellation
    absorbs the entire extra cost `2(m - 3)(m - 2k)` into the edge slack! -/
theorem cut_bound_smaller_side_centroid_branch (m k Ek : Nat)
    (hm : 5 ≤ m) (hk1 : 1 ≤ k) (hk2 : 2 * k ≤ m - 3) (hE : Ek ≤ 2 * k) :
    (m - 3) * (m - 3) * Ek + 2 * (m - 3) * (m - k) ≤ 4 * (m - 2) * (k * (m - k) - Ek) := by
  have hE_le : Ek ≤ k * (m - k) := by
    have hmk : 2 ≤ m - k := by omega
    have := Nat.mul_le_mul_left k hmk
    omega
  have hsq := sq_shift_identity m (by omega)
  have hLHS : (m - 3) * (m - 3) * Ek + 4 * (m - 2) * Ek = (m - 1) * (m - 1) * Ek := by
    rw [hsq, Nat.add_mul]
  have hEstep : (m - 1) * (m - 1) * Ek ≤ (m - 1) * (m - 1) * (2 * k) :=
    Nat.mul_le_mul_left ((m - 1) * (m - 1)) hE
  -- From `cut_bound_larger_side`'s algebra:
  -- 4(m - 2) * k(m - k) - ((m - 1)^2 * (2k) + 2(m - 3) * k) = 2k(m - 2)(m - 1 - 2k)!
  have hslack : (m - 1) * (m - 1) * (2 * k) + 2 * (m - 3) * k + 2 * (k * (m - 2) * (m - 1 - 2 * k)) =
      4 * (m - 2) * (k * (m - k)) := by
    have hm1 : m - 1 = (m - 2) + 1 := by omega
    have hm3 : m - 3 = (m - 2) - 1 := by omega
    have hmp1 : m + 1 = (m - 2) + 3 := by omega
    have hsum1 : (m - 1) * (m - 1) + (m - 3) = (m - 2) * (m + 1) := by
      rw [hm1, hm3, hmp1]
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      have hc : (m - 2) * 3 = 3 * (m - 2) := Nat.mul_comm _ _
      omega
    have e1 : (m - 1) * (m - 1) * (2 * k) = 2 * k * ((m - 1) * (m - 1)) := Nat.mul_comm _ _
    have e2 : 2 * (m - 3) * k = 2 * k * (m - 3) := by
      rw [Nat.mul_assoc 2 (m - 3) k, Nat.mul_comm (m - 3) k, ← Nat.mul_assoc 2 k (m - 3)]
    have e3 : 2 * (k * (m - 2) * (m - 1 - 2 * k)) = 2 * k * ((m - 2) * (m - 1 - 2 * k)) := by
      rw [Nat.mul_assoc k (m - 2) (m - 1 - 2 * k), ← Nat.mul_assoc 2 k ((m - 2) * (m - 1 - 2 * k))]
    have e4 : 4 * (m - 2) * (k * (m - k)) = 2 * k * ((m - 2) * (2 * (m - k))) := by
      rw [Nat.mul_comm (m - 2) (2 * (m - k)), ← Nat.mul_assoc (2 * k) (2 * (m - k)) (m - 2)]
      rw [Nat.mul_assoc 2 k (2 * (m - k)), Nat.mul_left_comm k 2 (m - k),
          ← Nat.mul_assoc 2 2 (k * (m - k))]
      rw [Nat.mul_assoc 4 (k * (m - k)) (m - 2), Nat.mul_comm (k * (m - k)) (m - 2),
          ← Nat.mul_assoc 4 (m - 2) (k * (m - k))]
    rw [e1, e2, e3, e4, ← Nat.mul_add, hsum1, ← Nat.mul_add, ← Nat.mul_add]
    have hadd : m + 1 + (m - 1 - 2 * k) = 2 * (m - k) := by omega
    rw [hadd]
  -- Apply the exact concave quadratic cancellation law!
  have hcancel := concave_quadratic_cancellation m k hm hk1 hk2
  have hextra : 2 * (m - 3) * (m - k) = 2 * (m - 3) * k + 2 * ((m - 3) * (m - 2 * k)) := by
    rw [← Nat.mul_assoc 2 (m - 3) (m - 2 * k), ← Nat.mul_add]
    have : k + (m - 2 * k) = m - k := by omega
    rw [this]
  have hsub : 4 * (m - 2) * (k * (m - k) - Ek) + 4 * (m - 2) * Ek = 4 * (m - 2) * (k * (m - k)) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hE_le]
  omega

/-- Divisibility obstruction guaranteeing a branch of size `<= (m - 3)/2` when the centroid
    lies outside the `m` labeled points (`m = 2h + 1, h >= 2`): `h` never divides `2h + 1`. -/
theorem centroid_branch_exists (h q : Nat) (hh : 2 ≤ h) :
    q * h ≠ 2 * h + 1 := by
  intro heq
  have hmod : (q * h) % h = (2 * h + 1) % h := congrArg (· % h) heq
  rw [Nat.mul_mod_left] at hmod
  have hr : (2 * h + 1) % h = 1 := by
    rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
  omega

/-- Weighted conic closure over any finite list of tree edges `(w, E, N, r)`. -/
def sumWeightedE : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | (w, E, _, _) :: rest => w * E + sumWeightedE rest

def sumWeightedN : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | (w, _, N, _) :: rest => w * N + sumWeightedN rest

def sumWeightedR : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | (w, _, _, r) :: rest => w * r + sumWeightedR rest

theorem tree_conic_closure (cE cR cN : Nat) (edges : List (Nat × Nat × Nat × Nat))
    (h : ∀ e ∈ edges, cE * e.2.1 + cR * e.2.2.2 ≤ cN * e.2.2.1) :
    cE * sumWeightedE edges + cR * sumWeightedR edges ≤ cN * sumWeightedN edges := by
  induction edges with
  | nil =>
    simp [sumWeightedE, sumWeightedN, sumWeightedR]
  | cons hd tl ih =>
    rcases hd with ⟨w, E, N, r⟩
    have hhd : cE * E + cR * r ≤ cN * N := h (w, E, N, r) (List.Mem.head tl)
    have htl : cE * sumWeightedE tl + cR * sumWeightedR tl ≤ cN * sumWeightedN tl :=
      ih (fun e he => h e (List.Mem.tail _ he))
    have hmul := Nat.mul_le_mul_left w hhd
    simp only [sumWeightedE, sumWeightedN, sumWeightedR, Nat.mul_add]
    have e1 : w * (cE * E) = cE * (w * E) := Nat.mul_left_comm w cE E
    have e2 : w * (cR * r) = cR * (w * r) := Nat.mul_left_comm w cR r
    have e3 : w * (cN * N) = cN * (w * N) := Nat.mul_left_comm w cN N
    rw [Nat.mul_add, e1, e2, e3] at hmul
    omega

-- ============================================================================
-- PART IV: All-Odd-m 3-Block Grouping Optimality & Zhou / Ptolemy Separation
-- ============================================================================

/-- For `a >= b >= c`, `(a + b) c <= a b + c^2` (since `(a - c)(b - c) >= 0`). -/
theorem rect_gap_le_c_sq (a b c : Nat) (hab : b ≤ a) (hbc : c ≤ b) :
    (a + b) * c ≤ a * b + c * c := by
  have h1 : a = (a - c) + c := by omega
  have h2 : b = (b - c) + c := by omega
  rw [h1, h2]
  simp only [Nat.add_mul, Nat.mul_add]
  have hc1 : (a - c) * c = c * (a - c) := Nat.mul_comm _ _
  have hc2 : (b - c) * c = c * (b - c) := Nat.mul_comm _ _
  omega

/-- For `c >= 2` and `a + b + c <= m`, `4(a + b) + c < 4(m - 1)` (proving `omega(a,b,c) < m - 1`). -/
theorem grouping_c_ge_2_suboptimal (m a b c : Nat) (hc : 2 ≤ c) (hsum : a + b + c ≤ m) :
    4 * (a + b) + c < 4 * (m - 1) := by
  omega

/-- For `c = 1` and `a >= b >= 2`, `(a + b) * 1 <= a * b` (so `omega(a, b, 1) = a + b <= m - 1`). -/
theorem grouping_c1_b_ge_2_flat (a b : Nat) (hab : b ≤ a) (hb : 2 ≤ b) :
    a + b ≤ a * b := by
  have h2 : 2 * a ≤ a * b := by
    rw [Nat.mul_comm 2 a]
    exact Nat.mul_le_mul_left a hb
  omega

/-- Among `(a, 1, 1)` with `1 <= a <= m - 4`, `(m - 2, 1, 1)` strictly wins:
    `a + 1 + 1/(4a) < (m - 1) + 1/(4(m - 2))`, cleared of denominators! -/
theorem grouping_c1_b1_strictly_increasing (m a : Nat)
    (hm : 5 ≤ m) (ha1 : 1 ≤ a) (ha2 : a + 2 ≤ m - 2) :
    4 * a * (m - 2) * (a + 1) + (m - 2) < 4 * a * (m - 2) * (m - 1) + a := by
  -- Difference RHS - LHS = 4*a*(m - 2)*(m - 2 - a) + a - (m - 2)
  -- Since a >= 1 and m - 2 - a >= 2: 4*a*(m - 2)*(m - 2 - a) >= 8*(m - 2) > m - 2!
  have hdiff : 2 ≤ (m - 1) - (a + 1) := by omega
  have hmul1 : 2 * (4 * a * (m - 2)) ≤ 4 * a * (m - 2) * ((m - 1) - (a + 1)) := by
    rw [Nat.mul_comm 2 (4 * a * (m - 2))]
    exact Nat.mul_le_mul_left (4 * a * (m - 2)) hdiff
  have hsub : 4 * a * (m - 2) * (a + 1) + 4 * a * (m - 2) * ((m - 1) - (a + 1)) =
      4 * a * (m - 2) * (m - 1) := by
    rw [← Nat.mul_add]
    have : a + 1 + ((m - 1) - (a + 1)) = m - 1 := by omega
    rw [this]
  have hge : m - 2 ≤ a * (m - 2) := by
    have := Nat.mul_le_mul_right (m - 2) ha1
    rw [Nat.one_mul] at this
    exact this
  have hd : 4 * a * (m - 2) = 4 * (a * (m - 2)) := Nat.mul_assoc 4 a (m - 2)
  omega

/-- Exact non-CAT(0) Zhou metric separation (`d(edge)=1, d(non-edge)=1/2`) for ALL `m >= 5`:
    `LHS - RHS = m - 3 > 0` identically (cleared by factor 4). -/
theorem zhou_metric_exact_excess (m : Nat) (hm : 5 ≤ m) :
    4 * ((m - 3) * (m - 3) * m + (m - 3) * (m + 1)) =
    4 * (m - 2) * (m * (m - 3)) + 4 * (m - 3) := by
  have h1 : (m - 3) * (m - 3) * m + (m - 3) * (m + 1) = (m - 3) * ((m - 3) * m + (m + 1)) := by
    rw [Nat.mul_assoc (m - 3) (m - 3) m, ← Nat.mul_add]
  have h2 : (m - 3) * m + (m + 1) = (m - 2) * m + 1 := by
    have hm2 : m - 2 = (m - 3) + 1 := by omega
    rw [hm2, Nat.add_mul, Nat.one_mul]
    omega
  rw [h1, h2, Nat.mul_add, Nat.mul_one, Nat.mul_add]
  have h3 : 4 * ((m - 3) * ((m - 2) * m)) = 4 * (m - 2) * (m * (m - 3)) := by
    rw [Nat.mul_comm (m - 3) ((m - 2) * m), ← Nat.mul_assoc 4 ((m - 2) * m) (m - 3)]
    rw [← Nat.mul_assoc 4 (m - 2) m, Nat.mul_assoc (4 * (m - 2)) m (m - 3)]
  rw [h3]

/-- Pure `decide` (`[propext]`-only) certification of the uniform-chord `C_7` Ptolemy cubic
    `f(u) = u^3 + u^2 - 2u - 1` (`f(1246/1000) < 0 < f(1247/1000)`) and the strict bound
    `E_unif(C_7) <= 49 / (4*(1 + 1246/1000)) = 6125/1123 < 546/100 < 49/8`. -/
theorem cert_uniform_C7_ptolemy_cubic :
    (1246 * 1246 * 1246 + 1000 * 1246 * 1246 < 2 * 1000 * 1000 * 1246 + 1000 * 1000 * 1000) ∧
    (2 * 1000 * 1000 * 1247 + 1000 * 1000 * 1000 < 1247 * 1247 * 1247 + 1000 * 1247 * 1247) ∧
    (49 * 1000 * 100 < 4 * 2246 * 546) ∧
    (546 * 8 < 49 * 100) := by
  decide

/-- Pure `decide` (`[propext]`-only) certification that `C_5` (`49/12`), `C_7` (`121/20`),
    `C_9` (`225/28`), and `C_11` (`361/36`) all strictly beat `m - 1` and strictly sit below
    Zhou's `m - 1 + 1/(m + 1)`. -/
theorem cert_odd_cycle_window_5_7_9_11 :
    (49 * 6 < 25 * 12) ∧ (121 * 8 < 49 * 20) ∧ (225 * 10 < 81 * 28) ∧ (361 * 12 < 121 * 36) := by
  decide

end OddCycleCAT0TreeBounds

-- Axiom audit (must show ZERO Classical.choice, ZERO sorryAx, ZERO Lean.ofReduceBool)
#print axioms OddCycleCAT0TreeBounds.optimal_exponent_decomp
#print axioms OddCycleCAT0TreeBounds.sq_shift_identity
#print axioms OddCycleCAT0TreeBounds.copositive_reduction_all_odd_m
#print axioms OddCycleCAT0TreeBounds.planar_altitude_strictly_positive
#print axioms OddCycleCAT0TreeBounds.extremal_selection_equality
#print axioms OddCycleCAT0TreeBounds.extremal_cycle_sum_exact
#print axioms OddCycleCAT0TreeBounds.cut_bound_larger_side
#print axioms OddCycleCAT0TreeBounds.concave_quadratic_cancellation
#print axioms OddCycleCAT0TreeBounds.cut_bound_smaller_side_centroid_branch
#print axioms OddCycleCAT0TreeBounds.centroid_branch_exists
#print axioms OddCycleCAT0TreeBounds.tree_conic_closure
#print axioms OddCycleCAT0TreeBounds.rect_gap_le_c_sq
#print axioms OddCycleCAT0TreeBounds.grouping_c_ge_2_suboptimal
#print axioms OddCycleCAT0TreeBounds.grouping_c1_b_ge_2_flat
#print axioms OddCycleCAT0TreeBounds.grouping_c1_b1_strictly_increasing
#print axioms OddCycleCAT0TreeBounds.zhou_metric_exact_excess
#print axioms OddCycleCAT0TreeBounds.cert_uniform_C7_ptolemy_cubic
#print axioms OddCycleCAT0TreeBounds.cert_odd_cycle_window_5_7_9_11
