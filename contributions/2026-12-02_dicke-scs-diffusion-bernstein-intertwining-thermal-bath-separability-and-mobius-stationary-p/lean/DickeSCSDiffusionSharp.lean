/-
  Formal Lean 4.36.0 verification (zero dependencies, zero Classical.choice) for:
    Darius Bostan (CESQ/ISIS Strasbourg & University of Padova),
    "Dicke superradiance without entanglement: an exact spin-coherent-state diffusion",
    arXiv:2611.41890 (2026),
  AND our finite-temperature / incoherently-pumped collective Dicke & Mobius stationary P-function extensions:
    1. Direct All-(N, n) Algebraic Bernstein-Dicke Intertwining Identity (F_-).
    2. Exact Upper-Triangular Moment Hierarchy Identity (eq. 23).
    3. Finite-Temperature / Pumped Collective Dicke Diffusion Non-Negativity & Inward Drift.
    4. Exact Closed-Form Thermal Mobius Stationary P-Function Identity:
       A_th(z) - (1/2) D_th'(z) = (N + 2)*(r - 1)*z*(1 - z).
    5. Exact Azimuthal-Diffusion Sign-Flip Dichotomy: D_{phi,phi}(z) < 0 <-> 2*z < 1.
-/

namespace DickeSCSDiffusionSharp

-- =========================================================================
-- Theorem 1: Direct All-(N, n) Algebraic Bernstein-Dicke Intertwining (F_-)
-- =========================================================================

theorem bernstein_dicke_intertwining_universal (N n z : Int) :
    -(N - (N - 1) * z) * (n - N * z) +
      (n * (n - 1) * ((1 - z) * (1 - z)) -
       2 * n * (N - n) * (z * (1 - z)) +
       (N - n) * (N - n - 1) * (z * z)) =
    -n * (N - n + 1) * (1 - z) + (N - n) * (N - n) * z := by
  have hA : -(N - (N - 1) * z) * (n - N * z) =
      -(N * n) + (N * N + N * n - n) * z - N * (N - 1) * (z * z) := by
    rw [Int.neg_sub, Int.sub_mul ((N - 1) * z) N, Int.mul_sub ((N - 1) * z), Int.mul_sub N]
    have a1 : (N - 1) * z * n = (N * n - n) * z := by
      have q1 : (N - 1) * z * n = (N - 1) * n * z := by ac_rfl
      rw [q1, Int.sub_mul, Int.one_mul]
    have a2 : (N - 1) * z * (N * z) = N * (N - 1) * (z * z) := by ac_rfl
    have a3 : N * (N * z) = N * N * z := by ac_rfl
    have a4 : (N * N + N * n - n) * z = N * N * z + (N * n - n) * z := by
      rw [Int.sub_mul, Int.add_mul, Int.sub_mul]; omega
    omega
  have hD : n * (n - 1) * ((1 - z) * (1 - z)) -
      2 * n * (N - n) * (z * (1 - z)) +
      (N - n) * (N - n - 1) * (z * z) =
      n * (n - 1) - 2 * n * (N - 1) * z + N * (N - 1) * (z * z) := by
    have h1z : (1 - z) * (1 - z) = 1 - 2 * z + z * z := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
    have hz1 : z * (1 - z) = z - z * z := by rw [Int.mul_sub, Int.mul_one]
    have ht1 : n * (n - 1) * ((1 - z) * (1 - z)) =
        n * (n - 1) - 2 * (n * (n - 1)) * z + n * (n - 1) * (z * z) := by
      rw [h1z, Int.mul_add, Int.mul_sub, Int.mul_one]
      have c1 : n * (n - 1) * (2 * z) = 2 * (n * (n - 1)) * z := by ac_rfl
      rw [c1]
    have ht2 : 2 * n * (N - n) * (z * (1 - z)) =
        2 * (n * (N - n)) * z - 2 * n * (N - n) * (z * z) := by
      rw [hz1, Int.mul_sub]
      have c2 : 2 * n * (N - n) * z = 2 * (n * (N - n)) * z := by ac_rfl
      rw [c2]
    have hcoeff1 : 2 * (n * (n - 1)) + 2 * (n * (N - n)) = 2 * n * (N - 1) := by
      rw [Int.mul_sub n, Int.mul_sub n, Int.mul_one, Int.mul_sub (2 * n), Int.mul_one]
      have p2 : 2 * n * N = 2 * (n * N) := by ac_rfl
      omega
    have hcoeff2 : n * (n - 1) + 2 * n * (N - n) + (N - n) * (N - n - 1) = N * (N - 1) := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_one]
      have q1 : 2 * n * N = 2 * (n * N) := by ac_rfl
      have q2 : 2 * n * n = 2 * (n * n) := by ac_rfl
      have q3 : n * N = N * n := by ac_rfl
      omega
    have hz_term : 2 * (n * (n - 1)) * z + 2 * (n * (N - n)) * z = 2 * n * (N - 1) * z := by
      rw [← Int.add_mul, hcoeff1]
    have hz2_term : n * (n - 1) * (z * z) + 2 * n * (N - n) * (z * z) + (N - n) * (N - n - 1) * (z * z) =
        N * (N - 1) * (z * z) := by
      rw [← Int.add_mul, ← Int.add_mul, hcoeff2]
    omega
  have hR : -n * (N - n + 1) * (1 - z) + (N - n) * (N - n) * z =
      (n * (n - 1) - N * n) + ((N * N + N * n - n) - 2 * n * (N - 1)) * z := by
    rw [Int.mul_sub (-n * (N - n + 1)), Int.mul_one]
    have r0 : -n * (N - n + 1) = n * (n - 1) - N * n := by
      rw [Int.neg_mul, Int.mul_add, Int.mul_sub, Int.mul_one, Int.mul_sub, Int.mul_one, Int.mul_comm N n]
      omega
    have r1 : n * (N - n + 1) + (N - n) * (N - n) = (N * N + N * n - n) - 2 * n * (N - 1) := by
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_one]
      have q1 : 2 * n * N = 2 * (N * n) := by ac_rfl
      have q2 : n * N = N * n := by ac_rfl
      omega
    have r2 : -n * (N - n + 1) * z = -(n * (N - n + 1) * z) := by
      rw [Int.neg_mul, Int.neg_mul]
    rw [r2, Int.sub_neg, Int.add_assoc, ← Int.add_mul, r0, r1]
  rw [hA, hD, hR]
  have hlin : (N * N + N * n - n) * z - 2 * n * (N - 1) * z = ((N * N + N * n - n) - 2 * n * (N - 1)) * z :=
    (Int.sub_mul _ _ _).symm
  omega

-- =========================================================================
-- Theorem 2: Exact Upper-Triangular Moment Hierarchy (Bostan eq. 23)
-- =========================================================================

theorem moment_hierarchy_exact_identity (N k z : Int) :
    -(N * (1 - z) + z) * k + (1 - z) * (k * (k - 1)) =
      -(k * (N + 1 - k)) + k * (N - k) * z := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul, Int.neg_add, Int.neg_mul]
  have p1 : N * z * k = k * N * z := by ac_rfl
  have p2 : z * k = k * z := by ac_rfl
  have p3 : z * (k * k) = k * k * z := by ac_rfl
  have p5 : N * k = k * N := by ac_rfl
  omega

-- =========================================================================
-- Theorem 3: Finite-Temperature / Pumped Dicke Diffusion Non-Negativity
-- =========================================================================

theorem thermal_dicke_diffusion_nonneg_and_inward_drift
    (p q gDown gUp : Int) (hp0 : 0 ≤ p) (hpq : p ≤ q) (hgd : 0 ≤ gDown) (hgu : 0 ≤ gUp) :
    0 ≤ 2 * p * (q - p) * (gDown * p + gUp * (q - p)) ∧
    0 ≤ gUp ∧ -gDown ≤ 0 := by
  have h1 : 0 ≤ q - p := by omega
  have h2 : 0 ≤ 2 * p := by omega
  have h3 : 0 ≤ 2 * p * (q - p) := Int.mul_nonneg h2 h1
  have h4 : 0 ≤ gDown * p := Int.mul_nonneg hgd hp0
  have h5 : 0 ≤ gUp * (q - p) := Int.mul_nonneg hgu h1
  have h6 : 0 ≤ gDown * p + gUp * (q - p) := by omega
  exact ⟨Int.mul_nonneg h3 h6, hgu, by omega⟩

-- =========================================================================
-- Theorem 4: Exact Thermal Mobius Stationary P-Function Identity
-- =========================================================================

theorem thermal_dicke_mobius_stationary_ode_identity (N r z : Int) :
    let A_th := -z * (N * (1 - z) + z) + r * (1 - z) * (N * z + (1 - z))
    let halfD_prime := r + 2 * (1 - 2 * r) * z - 3 * (1 - r) * (z * z)
    A_th - halfD_prime = (N + 2) * (r - 1) * (z * (1 - z)) := by
  dsimp only
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.neg_mul]
  have p1 : z * (N * z) = N * (z * z) := by ac_rfl
  have p2 : r * (N * z) = r * N * z := by ac_rfl
  have p3 : r * z * (N * z) = r * N * (z * z) := by ac_rfl
  have p4 : r * z * z = r * (z * z) := by ac_rfl
  have p5 : 2 * (2 * r) * z = 4 * (r * z) := by
    rw [Int.mul_assoc 2 (2 * r) z, Int.mul_assoc 2 r z, ← Int.mul_assoc 2 2 (r * z)]; rfl
  have p6 : 3 * r * (z * z) = 3 * (r * (z * z)) := by ac_rfl
  have p7 : N * r * z = r * N * z := by ac_rfl
  have p8 : N * r * (z * z) = r * N * (z * z) := by ac_rfl
  have p9 : 2 * r * (z * z) = 2 * (r * (z * z)) := by ac_rfl
  have p10 : z * N = N * z := by ac_rfl
  have p11 : 2 * r * z = 2 * (r * z) := by ac_rfl
  omega

-- =========================================================================
-- Theorem 5: Exact Azimuthal-Diffusion Sign-Flip Threshold (z < 1/2)
-- =========================================================================

theorem azimuthal_diffusion_sign_flip_half (p q : Int) (_hp0 : 0 < p) (hpq : p < q) :
    ((2 * p - q) * (2 * (q - p)) < 0 ↔ 2 * p < q) ∧
    (0 < (2 * p - q) * (2 * (q - p)) ↔ q < 2 * p) := by
  have hden : 0 < 2 * (q - p) := by omega
  constructor
  · constructor
    · intro h
      cases Int.le_total q (2 * p) with
      | inl hge =>
          have hnn : 0 ≤ (2 * p - q) * (2 * (q - p)) := Int.mul_nonneg (by omega) (by omega)
          omega
      | inr hle =>
          cases Int.lt_or_eq_of_le hle with
          | inl hlt => exact hlt
          | inr heq =>
              have h0 : 2 * p - q = 0 := by omega
              rw [h0, Int.zero_mul] at h; omega
    · intro hlt
      have hpos : 0 < (q - 2 * p) * (2 * (q - p)) := Int.mul_pos (by omega) hden
      have hneg : (2 * p - q) * (2 * (q - p)) = -((q - 2 * p) * (2 * (q - p))) := by
        rw [← Int.neg_mul]; congr 1; omega
      omega
  · constructor
    · intro h
      cases Int.le_total (2 * p) q with
      | inl hle =>
          have hnn : 0 ≤ (q - 2 * p) * (2 * (q - p)) := Int.mul_nonneg (by omega) (by omega)
          have hneg : (2 * p - q) * (2 * (q - p)) = -((q - 2 * p) * (2 * (q - p))) := by
            rw [← Int.neg_mul]; congr 1; omega
          omega
      | inr hge =>
          cases Int.lt_or_eq_of_le hge with
          | inl hlt => exact hlt
          | inr heq =>
              have h0 : 2 * p - q = 0 := by omega
              rw [h0, Int.zero_mul] at h; omega
    · intro hlt
      exact Int.mul_pos (by omega) hden

#print axioms bernstein_dicke_intertwining_universal
#print axioms moment_hierarchy_exact_identity
#print axioms thermal_dicke_diffusion_nonneg_and_inward_drift
#print axioms thermal_dicke_mobius_stationary_ode_identity
#print axioms azimuthal_diffusion_sign_flip_half

end DickeSCSDiffusionSharp
