/-
  Formal Lean 4.36.0 verification (zero dependencies, zero Classical.choice) for:
    Moritz Link, Lorenz Osburg, Moritz Scholz & Manuel Quaschner
    (Friedrich Schiller University Jena),
    "Dropping Three Bodies: Moment of Inertia and Side Ordering",
    arXiv:2611.41774 (2026),
  AND our arbitrary-mass / arbitrary-angular-momentum extensions:
    1. Exact Riccati sqrt(B) Concavity Identity (eq. 3.15).
    2. Exact Arbitrary-Mass Force-Matrix S Trace & Determinant Identities.
    3. Exact Arbitrary-Mass & Arbitrary-Angular-Momentum Kinematic Identity
       nu * (B*dg3 - g3*dB) = 2 * (-I_m * Kr + |r|^2 * L).
    4. Exact Mass-Shifted Side-Asymmetry Identity & Two-Equal-Mass Closure
       (m1 = m2, arbitrary m3 > 0).
    5. Exact Arbitrary-Mass Pair-Torque Identity.
-/

namespace DroppingThreeBodiesSharp

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 ≤ -x := by omega
      have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
      rw [← hsq]
      exact Int.mul_nonneg hn hn

-- =========================================================================
-- Theorem 1: Exact Riccati sqrt(B) Concavity Identity (eq. 3.15)
-- =========================================================================

theorem riccati_sqrtB_concavity_defect_nonpos (a b d : Int) :
    (a + d) * (a + d) - 2 * (a * a + 2 * (b * b) + d * d) =
      -((a - d) * (a - d) + 4 * (b * b)) ∧
    (a + d) * (a + d) - 2 * (a * a + 2 * (b * b) + d * d) ≤ 0 := by
  have h1 : (a + d) * (a + d) = a * a + 2 * (a * d) + d * d := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d a]; omega
  have h2 : (a - d) * (a - d) = a * a - 2 * (a * d) + d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d a]; omega
  have hs1 := sq_nonneg_int (a - d)
  have hs2 := sq_nonneg_int b
  exact ⟨by omega, by omega⟩

-- =========================================================================
-- Theorem 2: Exact Arbitrary-Mass Force-Matrix S Trace & Determinant Laws
-- =========================================================================

theorem force_matrix_S_trace_and_det_exact (m1 m2 m3 k12 k13 k23 : Int) :
    let m12 := m1 + m2
    let M := m12 + m3
    let A11 := m3 * (k12 * (m12 * m12) + k13 * (m2 * m2) + k23 * (m1 * m1))
    let A22 := m1 * m2 * M * (k13 + k23)
    let A12_sq := m1 * m2 * m3 * M * ((k13 * m2 - k23 * m1) * (k13 * m2 - k23 * m1))
    (A11 + A22 = m12 * (k12 * m3 * m12 + k13 * m2 * (m1 + m3) + k23 * m1 * (m2 + m3))) ∧
    (A11 * A22 - A12_sq = (m1 * m2 * m3 * m12 * m12) * (M * (k12 * k13 + k12 * k23 + k13 * k23))) := by
  dsimp only
  have htr :
      m3 * (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) +
      m1 * m2 * (m1 + m2 + m3) * (k13 + k23) =
      (m1 + m2) * (k12 * m3 * (m1 + m2) + k13 * m2 * (m1 + m3) + k23 * m1 * (m2 + m3)) := by
    have h12 : m3 * (k12 * ((m1 + m2) * (m1 + m2))) = (m1 + m2) * (k12 * m3 * (m1 + m2)) := by ac_rfl
    have h13 : m3 * (k13 * (m2 * m2)) + m1 * m2 * (m1 + m2 + m3) * k13 =
        (m1 + m2) * (k13 * m2 * (m1 + m3)) := by
      have c1 : m3 * (m2 * m2) + m1 * m2 * (m1 + m2 + m3) = (m1 + m2) * (m2 * (m1 + m3)) := by
        simp only [Int.mul_add, Int.add_mul]
        have p1 : m1 * m2 * m1 = m1 * (m2 * m1) := by ac_rfl
        have p2 : m1 * m2 * m2 = m2 * (m2 * m1) := by ac_rfl
        have p3 : m1 * m2 * m3 = m1 * (m2 * m3) := by ac_rfl
        have p4 : m3 * (m2 * m2) = m2 * (m2 * m3) := by ac_rfl
        omega
      have l1 : m3 * (k13 * (m2 * m2)) = k13 * (m3 * (m2 * m2)) := by ac_rfl
      have l2 : m1 * m2 * (m1 + m2 + m3) * k13 = k13 * (m1 * m2 * (m1 + m2 + m3)) := by ac_rfl
      have r1 : (m1 + m2) * (k13 * m2 * (m1 + m3)) = k13 * ((m1 + m2) * (m2 * (m1 + m3))) := by ac_rfl
      rw [l1, l2, ← Int.mul_add, c1, r1]
    have h23 : m3 * (k23 * (m1 * m1)) + m1 * m2 * (m1 + m2 + m3) * k23 =
        (m1 + m2) * (k23 * m1 * (m2 + m3)) := by
      have c2 : m3 * (m1 * m1) + m1 * m2 * (m1 + m2 + m3) = (m1 + m2) * (m1 * (m2 + m3)) := by
        simp only [Int.mul_add, Int.add_mul]
        have p1 : m1 * m2 * m1 = m1 * (m1 * m2) := by ac_rfl
        have p2 : m1 * m2 * m2 = m2 * (m1 * m2) := by ac_rfl
        have p3 : m1 * m2 * m3 = m2 * (m1 * m3) := by ac_rfl
        have p4 : m3 * (m1 * m1) = m1 * (m1 * m3) := by ac_rfl
        omega
      have l1 : m3 * (k23 * (m1 * m1)) = k23 * (m3 * (m1 * m1)) := by ac_rfl
      have l2 : m1 * m2 * (m1 + m2 + m3) * k23 = k23 * (m1 * m2 * (m1 + m2 + m3)) := by ac_rfl
      have r1 : (m1 + m2) * (k23 * m1 * (m2 + m3)) = k23 * ((m1 + m2) * (m1 * (m2 + m3))) := by ac_rfl
      rw [l1, l2, ← Int.mul_add, c2, r1]
    have hL : m3 * (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) =
        m3 * (k12 * ((m1 + m2) * (m1 + m2))) + m3 * (k13 * (m2 * m2)) + m3 * (k23 * (m1 * m1)) := by
      rw [Int.mul_add, Int.mul_add]
    have hL2 : m1 * m2 * (m1 + m2 + m3) * (k13 + k23) =
        m1 * m2 * (m1 + m2 + m3) * k13 + m1 * m2 * (m1 + m2 + m3) * k23 := Int.mul_add _ _ _
    have hR : (m1 + m2) * (k12 * m3 * (m1 + m2) + k13 * m2 * (m1 + m3) + k23 * m1 * (m2 + m3)) =
        (m1 + m2) * (k12 * m3 * (m1 + m2)) + (m1 + m2) * (k13 * m2 * (m1 + m3)) + (m1 + m2) * (k23 * m1 * (m2 + m3)) := by
      rw [Int.mul_add, Int.mul_add]
    omega
  have hdet :
      m3 * (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) *
      (m1 * m2 * (m1 + m2 + m3) * (k13 + k23)) -
      m1 * m2 * m3 * (m1 + m2 + m3) * ((k13 * m2 - k23 * m1) * (k13 * m2 - k23 * m1)) =
      m1 * m2 * m3 * (m1 + m2) * (m1 + m2) * ((m1 + m2 + m3) * (k12 * k13 + k12 * k23 + k13 * k23)) := by
    have hcore :
        (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) * (k13 + k23) -
        (k13 * m2 - k23 * m1) * (k13 * m2 - k23 * m1) =
        ((m1 + m2) * (m1 + m2)) * (k12 * k13 + k12 * k23 + k13 * k23) := by
      have hsq : (k13 * m2 - k23 * m1) * (k13 * m2 - k23 * m1) =
          k13 * k13 * (m2 * m2) - 2 * (k13 * k23 * (m1 * m2)) + k23 * k23 * (m1 * m1) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have s1 : k13 * m2 * (k13 * m2) = k13 * k13 * (m2 * m2) := by ac_rfl
        have s2 : k23 * m1 * (k23 * m1) = k23 * k23 * (m1 * m1) := by ac_rfl
        have s3 : k13 * m2 * (k23 * m1) = k13 * k23 * (m1 * m2) := by ac_rfl
        have s4 : k23 * m1 * (k13 * m2) = k13 * k23 * (m1 * m2) := by ac_rfl
        omega
      have hA : (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) * (k13 + k23) =
          k12 * ((m1 + m2) * (m1 + m2)) * k13 + k12 * ((m1 + m2) * (m1 + m2)) * k23 +
          k13 * (m2 * m2) * k13 + k13 * (m2 * m2) * k23 +
          k23 * (m1 * m1) * k13 + k23 * (m1 * m1) * k23 := by
        rw [Int.add_mul, Int.add_mul, Int.mul_add (k12 * ((m1 + m2) * (m1 + m2))),
            Int.mul_add (k13 * (m2 * m2)), Int.mul_add (k23 * (m1 * m1))]; omega
      have hB : ((m1 + m2) * (m1 + m2)) * (k12 * k13 + k12 * k23 + k13 * k23) =
          ((m1 + m2) * (m1 + m2)) * (k12 * k13) + ((m1 + m2) * (m1 + m2)) * (k12 * k23) +
          ((m1 + m2) * (m1 + m2)) * (k13 * k23) := by
        rw [Int.mul_add, Int.mul_add]
      have hm12 : ((m1 + m2) * (m1 + m2)) * (k13 * k23) =
          k13 * k23 * (m1 * m1) + 2 * (k13 * k23 * (m1 * m2)) + k13 * k23 * (m2 * m2) := by
        have h0 : (m1 + m2) * (m1 + m2) = m1 * m1 + 2 * (m1 * m2) + m2 * m2 := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm m2 m1]; omega
        rw [h0, Int.add_mul, Int.add_mul]
        have q1 : m1 * m1 * (k13 * k23) = k13 * k23 * (m1 * m1) := by ac_rfl
        have q2 : 2 * (m1 * m2) * (k13 * k23) = 2 * (k13 * k23 * (m1 * m2)) := by ac_rfl
        have q3 : m2 * m2 * (k13 * k23) = k13 * k23 * (m2 * m2) := by ac_rfl
        omega
      have t1 : k13 * (m2 * m2) * k13 = k13 * k13 * (m2 * m2) := by ac_rfl
      have t2 : k23 * (m1 * m1) * k23 = k23 * k23 * (m1 * m1) := by ac_rfl
      have t3 : k13 * (m2 * m2) * k23 = k13 * k23 * (m2 * m2) := by ac_rfl
      have t4 : k23 * (m1 * m1) * k13 = k13 * k23 * (m1 * m1) := by ac_rfl
      have t5 : k12 * ((m1 + m2) * (m1 + m2)) * k13 = ((m1 + m2) * (m1 + m2)) * (k12 * k13) := by ac_rfl
      have t6 : k12 * ((m1 + m2) * (m1 + m2)) * k23 = ((m1 + m2) * (m1 + m2)) * (k12 * k23) := by ac_rfl
      omega
    have hL : m3 * (k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) *
        (m1 * m2 * (m1 + m2 + m3) * (k13 + k23)) =
        (m1 * m2 * m3 * (m1 + m2 + m3)) *
        ((k12 * ((m1 + m2) * (m1 + m2)) + k13 * (m2 * m2) + k23 * (m1 * m1)) * (k13 + k23)) := by ac_rfl
    have hR : m1 * m2 * m3 * (m1 + m2) * (m1 + m2) * ((m1 + m2 + m3) * (k12 * k13 + k12 * k23 + k13 * k23)) =
        (m1 * m2 * m3 * (m1 + m2 + m3)) *
        (((m1 + m2) * (m1 + m2)) * (k12 * k13 + k12 * k23 + k13 * k23)) := by ac_rfl
    rw [hL, hR, ← Int.mul_sub, hcore]
  exact ⟨htr, hdet⟩

-- =========================================================================
-- Theorem 3: Generalized Arbitrary-Mass & Arbitrary-L Kinematic Identity
-- =========================================================================

private theorem planar_vec_kinematic_core (rx ry drx dry zx zy dzx dzy : Int) :
    (rx * zy - ry * zx) * (-(drx * zx + dry * zy + (rx * dzx + ry * dzy))) +
    (rx * zx + ry * zy) * (drx * zy - dry * zx + (rx * dzy - ry * dzx)) =
    -(zx * zx + zy * zy) * (rx * dry - ry * drx) + (rx * rx + ry * ry) * (zx * dzy - zy * dzx) := by
  have h1 : (rx * zy - ry * zx) * (-(drx * zx + dry * zy)) +
      (rx * zx + ry * zy) * (drx * zy - dry * zx) =
      -(zx * zx + zy * zy) * (rx * dry - ry * drx) := by
    simp only [Int.neg_add, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_neg, Int.neg_mul]
    have e1 : rx * zy * (drx * zx) = rx * zx * (drx * zy) := by ac_rfl
    have e2 : ry * zx * (dry * zy) = ry * zy * (dry * zx) := by ac_rfl
    have e3 : ry * zx * (drx * zx) = zx * zx * (ry * drx) := by ac_rfl
    have e4 : rx * zy * (dry * zy) = zy * zy * (rx * dry) := by ac_rfl
    have e5 : rx * zx * (dry * zx) = zx * zx * (rx * dry) := by ac_rfl
    have e6 : ry * zy * (drx * zy) = zy * zy * (ry * drx) := by ac_rfl
    omega
  have h2 : (rx * zy - ry * zx) * (-(rx * dzx + ry * dzy)) +
      (rx * zx + ry * zy) * (rx * dzy - ry * dzx) =
      (rx * rx + ry * ry) * (zx * dzy - zy * dzx) := by
    simp only [Int.neg_add, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_neg]
    have e1 : rx * zy * (ry * dzy) = ry * zy * (rx * dzy) := by ac_rfl
    have e2 : ry * zx * (rx * dzx) = rx * zx * (ry * dzx) := by ac_rfl
    have e3 : rx * zy * (rx * dzx) = rx * rx * (zy * dzx) := by ac_rfl
    have e4 : ry * zx * (ry * dzy) = ry * ry * (zx * dzy) := by ac_rfl
    have e5 : rx * zx * (rx * dzy) = rx * rx * (zx * dzy) := by ac_rfl
    have e6 : ry * zy * (ry * dzx) = ry * ry * (zy * dzx) := by ac_rfl
    omega
  rw [Int.neg_add, Int.mul_add (rx * zy - ry * zx), Int.mul_add (rx * zx + ry * zy)]
  omega

theorem generalized_kinematic_identity_all_masses_all_L
    (rx ry drx dry zx zy dzx dzy mu nu : Int) :
    let B := rx * zy - ry * zx
    let g3 := -2 * (rx * zx + ry * zy)
    let dB := (drx * zy - dry * zx) + (rx * dzy - ry * dzx)
    let dg3 := -2 * ((drx * zx + dry * zy) + (rx * dzx + ry * dzy))
    let r2 := rx * rx + ry * ry
    let z2 := zx * zx + zy * zy
    let Kr := rx * dry - ry * drx
    let Kz := zx * dzy - zy * dzx
    let Im := mu * r2 + nu * z2
    let L := mu * Kr + nu * Kz
    nu * (B * dg3 - g3 * dB) = 2 * (-Im * Kr + r2 * L) := by
  dsimp only
  have hcore := planar_vec_kinematic_core rx ry drx dry zx zy dzx dzy
  have hvec :
      (rx * zy - ry * zx) * (-2 * (drx * zx + dry * zy + (rx * dzx + ry * dzy))) -
      -2 * (rx * zx + ry * zy) * (drx * zy - dry * zx + (rx * dzy - ry * dzx)) =
      2 * (-(zx * zx + zy * zy) * (rx * dry - ry * drx) + (rx * rx + ry * ry) * (zx * dzy - zy * dzx)) := by
    have p1 : (rx * zy - ry * zx) * (-2 * (drx * zx + dry * zy + (rx * dzx + ry * dzy))) =
        2 * ((rx * zy - ry * zx) * (-(drx * zx + dry * zy + (rx * dzx + ry * dzy)))) := by
      have hneg : (-2 : Int) * (drx * zx + dry * zy + (rx * dzx + ry * dzy)) =
          2 * (-(drx * zx + dry * zy + (rx * dzx + ry * dzy))) := by omega
      rw [hneg]; ac_rfl
    have p2 : -2 * (rx * zx + ry * zy) * (drx * zy - dry * zx + (rx * dzy - ry * dzx)) =
        -(2 * ((rx * zx + ry * zy) * (drx * zy - dry * zx + (rx * dzy - ry * dzx)))) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc 2]
    rw [p1, p2, Int.sub_neg, ← Int.mul_add, hcore]
  rw [hvec]
  have hnu : nu * (2 * (-(zx * zx + zy * zy) * (rx * dry - ry * drx) + (rx * rx + ry * ry) * (zx * dzy - zy * dzx))) =
      2 * (-(mu * (rx * rx + ry * ry) + nu * (zx * zx + zy * zy)) * (rx * dry - ry * drx) +
           (rx * rx + ry * ry) * (mu * (rx * dry - ry * drx) + nu * (zx * dzy - zy * dzx))) := by
    rw [Int.mul_left_comm nu 2]
    congr 1
    rw [Int.mul_add nu]
    have c1 : nu * (-(zx * zx + zy * zy) * (rx * dry - ry * drx)) =
        -(nu * (zx * zx + zy * zy) * (rx * dry - ry * drx)) := by
      rw [Int.neg_mul (zx * zx + zy * zy), Int.mul_neg nu]; congr 1; ac_rfl
    have c2 : nu * ((rx * rx + ry * ry) * (zx * dzy - zy * dzx)) =
        (rx * rx + ry * ry) * (nu * (zx * dzy - zy * dzx)) := by ac_rfl
    have c3 : -(mu * (rx * rx + ry * ry) + nu * (zx * zx + zy * zy)) * (rx * dry - ry * drx) =
        -((rx * rx + ry * ry) * (mu * (rx * dry - ry * drx))) -
        nu * (zx * zx + zy * zy) * (rx * dry - ry * drx) := by
      rw [Int.neg_mul, Int.add_mul, Int.neg_add]
      have pA : mu * (rx * rx + ry * ry) * (rx * dry - ry * drx) =
          (rx * rx + ry * ry) * (mu * (rx * dry - ry * drx)) := by ac_rfl
      omega
    have c4 : (rx * rx + ry * ry) * (mu * (rx * dry - ry * drx) + nu * (zx * dzy - zy * dzx)) =
        (rx * rx + ry * ry) * (mu * (rx * dry - ry * drx)) +
        (rx * rx + ry * ry) * (nu * (zx * dzy - zy * dzx)) := Int.mul_add _ _ _
    omega
  exact hnu

-- =========================================================================
-- Theorem 4: Exact Mass-Shifted Side-Asymmetry & Two-Equal-Mass Closure
-- =========================================================================

private theorem side_asymmetry_1d (m1 m2 r z : Int) :
    ((m1 + m2) * z - m1 * r) * ((m1 + m2) * z - m1 * r) -
    ((m1 + m2) * z + m2 * r) * ((m1 + m2) * z + m2 * r) =
    (m1 + m2) * (m1 - m2) * (r * r) - 2 * (m1 + m2) * (m1 + m2) * (r * z) := by
  have h1 : ((m1 + m2) * z - m1 * r) * ((m1 + m2) * z - m1 * r) =
      ((m1 + m2) * z) * ((m1 + m2) * z) - 2 * (m1 * ((m1 + m2) * (r * z))) + m1 * m1 * (r * r) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have p1 : m1 * r * (m1 * r) = m1 * m1 * (r * r) := by ac_rfl
    have p2 : (m1 + m2) * z * (m1 * r) = m1 * ((m1 + m2) * (r * z)) := by ac_rfl
    have p3 : m1 * r * ((m1 + m2) * z) = m1 * ((m1 + m2) * (r * z)) := by ac_rfl
    omega
  have h2 : ((m1 + m2) * z + m2 * r) * ((m1 + m2) * z + m2 * r) =
      ((m1 + m2) * z) * ((m1 + m2) * z) + 2 * (m2 * ((m1 + m2) * (r * z))) + m2 * m2 * (r * r) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have p1 : m2 * r * (m2 * r) = m2 * m2 * (r * r) := by ac_rfl
    have p2 : (m1 + m2) * z * (m2 * r) = m2 * ((m1 + m2) * (r * z)) := by ac_rfl
    have p3 : m2 * r * ((m1 + m2) * z) = m2 * ((m1 + m2) * (r * z)) := by ac_rfl
    omega
  have h3 : (m1 + m2) * (m1 - m2) * (r * r) = m1 * m1 * (r * r) - m2 * m2 * (r * r) := by
    have p0 : (m1 + m2) * (m1 - m2) = m1 * m1 - m2 * m2 := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm m2 m1]; omega
    rw [p0, Int.sub_mul]
  have h4 : 2 * (m1 + m2) * (m1 + m2) * (r * z) =
      2 * (m1 * ((m1 + m2) * (r * z))) + 2 * (m2 * ((m1 + m2) * (r * z))) := by
    have q1 : 2 * (m1 + m2) * (m1 + m2) * (r * z) = 2 * ((m1 + m2) * ((m1 + m2) * (r * z))) := by ac_rfl
    rw [q1, Int.add_mul m1 m2, Int.mul_add]
  omega

theorem mass_shifted_side_asymmetry_exact (m1 m2 rx ry zx zy : Int) :
    let m12 := m1 + m2
    let a1_sq := (m12 * zx - m1 * rx) * (m12 * zx - m1 * rx) + (m12 * zy - m1 * ry) * (m12 * zy - m1 * ry)
    let a2_sq := (m12 * zx + m2 * rx) * (m12 * zx + m2 * rx) + (m12 * zy + m2 * ry) * (m12 * zy + m2 * ry)
    let a3_sq := rx * rx + ry * ry
    a1_sq - a2_sq - m12 * (m1 - m2) * a3_sq = -2 * m12 * m12 * (rx * zx + ry * zy) := by
  dsimp only
  have hx := side_asymmetry_1d m1 m2 rx zx
  have hy := side_asymmetry_1d m1 m2 ry zy
  rw [Int.mul_add ((m1 + m2) * (m1 - m2)), Int.mul_add (-2 * (m1 + m2) * (m1 + m2))]
  have hn1 : -2 * (m1 + m2) * (m1 + m2) * (rx * zx) = -(2 * (m1 + m2) * (m1 + m2) * (rx * zx)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_mul]
  have hn2 : -2 * (m1 + m2) * (m1 + m2) * (ry * zy) = -(2 * (m1 + m2) * (m1 + m2) * (ry * zy)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_mul]
  omega

-- =========================================================================
-- Theorem 5: Exact Arbitrary-Mass Pair-Torque Identity (dot K_r)
-- =========================================================================

theorem arbitrary_mass_pair_torque_exact (m1 m2 k12 k13 k23 rx ry zx zy : Int) :
    let B := rx * zy - ry * zx
    let fx := m1 * k23 * ((m1 + m2) * zx - m1 * rx) - m2 * k13 * ((m1 + m2) * zx + m2 * rx) - (m1 + m2) * (m1 + m2) * k12 * rx
    let fy := m1 * k23 * ((m1 + m2) * zy - m1 * ry) - m2 * k13 * ((m1 + m2) * zy + m2 * ry) - (m1 + m2) * (m1 + m2) * k12 * ry
    rx * fy - ry * fx = (m1 + m2) * B * (m1 * k23 - m2 * k13) := by
  dsimp only
  have h1 : rx * (m1 * k23 * ((m1 + m2) * zy - m1 * ry)) - ry * (m1 * k23 * ((m1 + m2) * zx - m1 * rx)) =
      (m1 + m2) * (rx * zy - ry * zx) * (m1 * k23) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub (m1 + m2), Int.sub_mul]
    have a1 : rx * (m1 * k23 * ((m1 + m2) * zy)) = (m1 + m2) * (rx * zy) * (m1 * k23) := by ac_rfl
    have a2 : ry * (m1 * k23 * ((m1 + m2) * zx)) = (m1 + m2) * (ry * zx) * (m1 * k23) := by ac_rfl
    have a3 : rx * (m1 * k23 * (m1 * ry)) = ry * (m1 * k23 * (m1 * rx)) := by ac_rfl
    omega
  have h2 : rx * (m2 * k13 * ((m1 + m2) * zy + m2 * ry)) - ry * (m2 * k13 * ((m1 + m2) * zx + m2 * rx)) =
      (m1 + m2) * (rx * zy - ry * zx) * (m2 * k13) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_sub (m1 + m2), Int.sub_mul]
    have b1 : rx * (m2 * k13 * ((m1 + m2) * zy)) = (m1 + m2) * (rx * zy) * (m2 * k13) := by ac_rfl
    have b2 : ry * (m2 * k13 * ((m1 + m2) * zx)) = (m1 + m2) * (ry * zx) * (m2 * k13) := by ac_rfl
    have b3 : rx * (m2 * k13 * (m2 * ry)) = ry * (m2 * k13 * (m2 * rx)) := by ac_rfl
    omega
  have h3 : rx * ((m1 + m2) * (m1 + m2) * k12 * ry) = ry * ((m1 + m2) * (m1 + m2) * k12 * rx) := by ac_rfl
  rw [Int.mul_sub rx, Int.mul_sub rx, Int.mul_sub ry, Int.mul_sub ry, Int.mul_sub ((m1 + m2) * (rx * zy - ry * zx))]
  omega

#print axioms riccati_sqrtB_concavity_defect_nonpos
#print axioms force_matrix_S_trace_and_det_exact
#print axioms generalized_kinematic_identity_all_masses_all_L
#print axioms mass_shifted_side_asymmetry_exact
#print axioms arbitrary_mass_pair_torque_exact

end DroppingThreeBodiesSharp
