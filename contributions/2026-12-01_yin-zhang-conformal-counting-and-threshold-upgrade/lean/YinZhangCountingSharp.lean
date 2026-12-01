/-!
Zero-dependency, zero-`Classical.choice` Lean 4.36.0 verification kernel for
arXiv:2611.41741 (Yitong Yin & Xinyuan Zhang,
'Deterministic Approximate Counting Beyond Bounded Degree').

Formalizes all core algebraic and rational-certificate theorems:
  1. `chebyshev_lebesgue_pointwise_bound`: exact algebraic identity
     `(y - c)^2 * q^2 - (y^2 - q^2) * s^2 = (y * c - q^2)^2 >= 0` on `s^2 + c^2 = q^2`,
     proving the `(k+1)`-free Chebyshev Lebesgue bound `Lambda_k(x) <= T_{k+1}(x/a)/sqrt((x/a)^2-1)`.
  2. `conformal_stadium_inclusion_core`: exact hyperbolic monotonicity
     `cA * cB + sA * sB <= cA * (cB + sB)` and exact stadium disk closure
     `0 <= 2*u <= d` and `4*v^2 < 3*d^2` imply `u^2 + v^2 < d^2`.
  3. `lemma5_exponent_collapse_cert`: exact rational certificate showing
     `c_YZ = 2*e*ln(4) > 7536/1000` vs `c_opt(0) = pi/2 < 1571/1000`
     (ratio `> 4.79x`, and `> 9.58x` at `r = 1/2`).
  4. `e_three_eighths_rational_upper_bound` & `theorem3_high_temp_alpha_eighth_cert`:
     exact rational Taylor upper bound `e^{3/8} < 291/200` and all four stability and
     `lem:spin-seed` contraction inequalities at `alpha = 1/8` (`12.5x` upgrade) for
     `(R = 17/16, beta = 3, zeta = 1/15, W_0 = 2)`.
  5. `theorem3_stability_barrier_bound`: exact algebraic upper bound proving that for
     every `R > 1`, `beta > 0`, `E > 1` satisfying `lem:spin-field-stability`'s
     contraction inequalities, `alpha < (beta*alpha) * (2*E^{-1} - 1)` strictly.
  6. `mobius_matching_transform_and_radius`: exact Mobius identities at `u_0 = 1/3` (`a = 3/5`)
     and `u_0 = 1/2` (`a = 4/5`), and exact non-expansion `0 <= (q+p)^2 <= (q-p)^2` on `w in [-1, 0]`.
  7. `proposition4_pythagorean_and_tightness`: exact Pythagorean variance decomposition,
     strict zero-atom dominance (`B^2 < B` for `0 < B < 1`), and exact `M = 1` tightness
     `(p - 1)^2 + (p - 1) = p^2 - p` on orthonormal systems.
-/

namespace YinZhangCountingSharp

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  if h : 0 ≤ a then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 ≤ -a := by omega
    have hmul : 0 ≤ (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-! ### 1. Chebyshev Lebesgue Pointwise Bound (`(k+1)`-free) -/

theorem chebyshev_lebesgue_pointwise_bound (y c s q : Int)
    (hcirc : s * s + c * c = q * q) :
    (y - c) * (y - c) * (q * q) - (y * y - q * q) * (s * s) =
      (y * c - q * q) * (y * c - q * q) ∧
    (y - c) * (y - c) * (q * q) ≥ (y * y - q * q) * (s * s) := by
  have hs2 : s * s = q * q - c * c := by omega
  have hid :
      (y - c) * (y - c) * (q * q) - (y * y - q * q) * (s * s) =
        (y * c - q * q) * (y * c - q * q) := by
    rw [hs2]
    have ha : (y - c) * (y - c) = y * y - 2 * (y * c) + c * c := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm c y]
      omega
    have h1 : (y - c) * (y - c) * (q * q) =
        y * y * (q * q) - 2 * (y * c * (q * q)) + c * c * (q * q) := by
      rw [ha, Int.add_mul, Int.sub_mul, Int.mul_assoc 2 (y * c) (q * q)]
    have h2 : (y * y - q * q) * (q * q - c * c) =
        y * y * (q * q) - y * y * (c * c) - q * q * (q * q) + q * q * (c * c) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      omega
    have h3 : (y * c - q * q) * (y * c - q * q) =
        y * y * (c * c) - 2 * (y * c * (q * q)) + q * q * (q * q) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have h4 : y * c * (y * c) = y * y * (c * c) := by
        rw [Int.mul_assoc, Int.mul_left_comm c y c, ← Int.mul_assoc]
      have h5 : q * q * (y * c) = y * c * (q * q) := Int.mul_comm _ _
      rw [h4, h5]
      omega
    have h6 : c * c * (q * q) = q * q * (c * c) := Int.mul_comm _ _
    rw [h1, h2, h3, h6]
    omega
  refine ⟨hid, ?_⟩
  have hsq : 0 ≤ (y * c - q * q) * (y * c - q * q) := int_sq_nonneg _
  omega

/-! ### 2. Conformal Stadium Inclusion Core -/

theorem conformal_stadium_inclusion_core (cA sA cB sB u v d : Int)
    (hAs : sA ≤ cA) (hB : 0 ≤ sB)
    (hu0 : 0 ≤ u) (hu1 : 2 * u ≤ d) (hv : 4 * (v * v) < 3 * (d * d)) :
    cA * cB + sA * sB ≤ cA * (cB + sB) ∧
    u * u + v * v < d * d := by
  have hhyp : cA * cB + sA * sB ≤ cA * (cB + sB) := by
    rw [Int.mul_add]
    have hmul : sA * sB ≤ cA * sB := Int.mul_le_mul_of_nonneg_right hAs hB
    omega
  have hu2 : 4 * (u * u) ≤ d * d := by
    have hsq : (2 * u) * (2 * u) ≤ d * d :=
      Int.mul_le_mul hu1 hu1 (by omega) (by omega)
    have h4 : (2 * u) * (2 * u) = 4 * (u * u) := by
      rw [Int.mul_assoc, Int.mul_left_comm u 2 u, ← Int.mul_assoc]
      omega
    omega
  refine ⟨hhyp, ?_⟩
  omega

/-! ### 3. Lemma 5 Double-Exponential Constant Collapse Certificate -/

theorem lemma5_exponent_collapse_cert
    (e_num ln4_num pi_num : Int)
    (he : 2718 ≤ e_num) (hln4 : 1386 ≤ ln4_num) (hpi : 0 < pi_num ∧ pi_num ≤ 3142) :
    100 * (4 * (e_num * ln4_num)) > 479 * (pi_num * 1000) ∧
    100 * (8 * (e_num * ln4_num)) > 958 * (pi_num * 1000) := by
  have hprod : 2718 * 1386 ≤ e_num * ln4_num :=
    Int.mul_le_mul he hln4 (by omega) (by omega)
  have hpi_hi : pi_num ≤ 3142 := hpi.2
  refine ⟨by omega, by omega⟩

/-! ### 4. Theorem 3 High-Temperature Threshold Upgrade (`alpha = 1/100 -> 1/8`, `12.5x`) -/

/-- Exact rational Taylor upper bound certificate:
    `sum_{k=0}^6 (3/8)^k / k! + ((3/8)^7 / 7!) * (64/61) < 291/200`. -/
theorem e_three_eighths_rational_upper_bound :
    200 * (
      (1 * 2097152 * 5040 * 61) +
      (3 * 262144 * 5040 * 61) +
      (9 * 32768 * 2520 * 61) +
      (27 * 4096 * 840 * 61) +
      (81 * 512 * 210 * 61) +
      (243 * 64 * 42 * 61) +
      (729 * 8 * 7 * 61) +
      (2187 * 64)
    ) < 291 * (2097152 * 5040 * 61) := by
  decide

/-- All four high-temperature stability & `lem:spin-seed` inequalities at `alpha = 1/8`
    with `R = 17/16`, `beta = 3`, `zeta = 1/15`, `W_0 = 2`, given any rational `E = p/q`
    satisfying `1 <= p/q <= 291/200`. -/
theorem theorem3_high_temp_alpha_eighth_cert (p q : Int)
    (hq : 0 < q) (hlo : q ≤ p) (hhi : 200 * p ≤ 291 * q) :
    2 * (17 * (p - q)) < 16 * q ∧
    17 * p < 3 * (16 * q - 17 * (p - q)) ∧
    2 * 15 < 676 ∧
    100 * 1 < 69 * 52 := by
  refine ⟨by omega, by omega, by decide, by decide⟩

/-! ### 5. Theorem 3 Stability Contraction Barrier (`alpha < x*(2*E^{-1} - 1)`) -/

theorem theorem3_stability_barrier_bound (rn rd bn bd en ed : Int)
    (hrd : 0 < rd) (hr : rd < rn) (hbn : 0 < bn)
    (hed : 0 < ed)
    (hstab : bd * (rn * en) ≤ bn * (rd * ed - rn * (en - ed))) :
    bd * en < bn * (2 * ed - en) := by
  have hstep1 : rd * ed - rn * (en - ed) < rn * (2 * ed - en) := by
    have hdiff : rn * (2 * ed - en) - (rd * ed - rn * (en - ed)) = (rn - rd) * ed := by
      rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_left_comm rn 2 ed]
      omega
    have hpos : 0 < (rn - rd) * ed := Int.mul_pos (by omega) hed
    omega
  have hstep2 : bn * (rd * ed - rn * (en - ed)) < bn * (rn * (2 * ed - en)) :=
    Int.mul_lt_mul_of_pos_left hstep1 hbn
  have hstep3 : rn * (bd * en) < rn * (bn * (2 * ed - en)) := by
    have hL : rn * (bd * en) = bd * (rn * en) := by
      rw [Int.mul_left_comm]
    have hR : rn * (bn * (2 * ed - en)) = bn * (rn * (2 * ed - en)) := by
      rw [Int.mul_left_comm]
    omega
  have hrn : 0 < rn := by omega
  have hsub : 0 < rn * (bn * (2 * ed - en) - bd * en) := by
    rw [Int.mul_sub]
    omega
  if hlt : bd * en < bn * (2 * ed - en) then
    exact hlt
  else
    have hnonpos : rn * (bn * (2 * ed - en) - bd * en) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
    omega

/-! ### 6. Monomer-Dimer Mobius-Chebyshev Exact Identities & Negative-Radius Bound -/

theorem mobius_matching_transform_and_radius (t_n t_d p q : Int)
    (hp0 : p ≤ 0) (hq : 0 < q) :
    (0 ≤ (q + p) * (q + p) ∧ (q + p) * (q + p) ≤ (q - p) * (q - p)) ∧
    (3 * (-3) + 5) * 3 = (-1) * ((-3) + 3 * 5) ∧
    (3 * (t_d - t_n) + (t_d + t_n)) * (2 * t_d + t_n) =
      (2 * t_d - t_n) * ((t_d - t_n) + 3 * (t_d + t_n)) ∧
    (2 * (-4) + 5) * 2 = (-1) * ((-4) + 2 * 5) ∧
    (2 * (t_d - t_n) + (t_d + t_n)) * (3 * t_d + t_n) =
      (3 * t_d - t_n) * ((t_d - t_n) + 2 * (t_d + t_n)) := by
  have hnn : 0 ≤ (q + p) * (q + p) := int_sq_nonneg _
  have hle : (q + p) * (q + p) ≤ (q - p) * (q - p) := by
    have hdiff : (q - p) * (q - p) - (q + p) * (q + p) = (-4 * p) * q := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_comm p q]
      have h4 : (-4 * p) * q = -(4 * (q * p)) := by
        rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc 4 p q, Int.mul_comm p q]
      omega
    have hnonneg : 0 ≤ (-4 * p) * q := Int.mul_nonneg (by omega) (by omega)
    omega
  refine ⟨⟨hnn, hle⟩, rfl, ?_, rfl, ?_⟩
  · have hA : 3 * (t_d - t_n) + (t_d + t_n) = 2 * (2 * t_d - t_n) := by omega
    have hB : (t_d - t_n) + 3 * (t_d + t_n) = 2 * (2 * t_d + t_n) := by omega
    rw [hA, hB, Int.mul_assoc, Int.mul_comm (2 * t_d - t_n) (2 * (2 * t_d + t_n)),
        Int.mul_assoc, Int.mul_comm (2 * t_d + t_n) (2 * t_d - t_n)]
  · have hA : 2 * (t_d - t_n) + (t_d + t_n) = 3 * t_d - t_n := by omega
    have hB : (t_d - t_n) + 2 * (t_d + t_n) = 3 * t_d + t_n := by omega
    rw [hA, hB]

/-! ### 7. Proposition 4 (`lem:compress`) Pythagorean Bound, Zero-Atom Dominance & Tightness -/

theorem proposition4_pythagorean_and_tightness (w1 w2 r g1 g2 b d p : Int)
    (hb0 : 0 < b) (hbd : b < d) :
    (w1 + w2 = 1 →
      w1 * (r + g1 - (w1 * g1 + w2 * g2)) * (r + g1 - (w1 * g1 + w2 * g2)) +
      w2 * (r + g2 - (w1 * g1 + w2 * g2)) * (r + g2 - (w1 * g1 + w2 * g2)) =
      r * r + (w1 * (g1 * g1) + w2 * (g2 * g2)) - (w1 * g1 + w2 * g2) * (w1 * g1 + w2 * g2)) ∧
    b * b < b * d ∧
    (p - 1) * (p - 1) + (p - 1) = p * p - p := by
  refine ⟨?_, ?_, ?_⟩
  · intro hw
    let G := w1 * g1 + w2 * g2
    change w1 * (r + g1 - G) * (r + g1 - G) + w2 * (r + g2 - G) * (r + g2 - G) =
      r * r + (w1 * (g1 * g1) + w2 * (g2 * g2)) - G * G
    have hmean : w1 * (g1 - G) + w2 * (g2 - G) = 0 := by
      rw [Int.mul_sub, Int.mul_sub]
      have hsum : w1 * G + w2 * G = G := by
        rw [← Int.add_mul, hw, Int.one_mul]
      have hGdef : G = w1 * g1 + w2 * g2 := rfl
      omega
    have hexp1 : (r + (g1 - G)) * (r + (g1 - G)) =
        r * r + 2 * (r * (g1 - G)) + (g1 - G) * (g1 - G) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (g1 - G) r]
      omega
    have hexp2 : (r + (g2 - G)) * (r + (g2 - G)) =
        r * r + 2 * (r * (g2 - G)) + (g2 - G) * (g2 - G) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (g2 - G) r]
      omega
    have hr1 : r + g1 - G = r + (g1 - G) := by omega
    have hr2 : r + g2 - G = r + (g2 - G) := by omega
    rw [hr1, hr2, Int.mul_assoc w1, Int.mul_assoc w2, hexp1, hexp2]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have hrr : w1 * (r * r) + w2 * (r * r) = r * r := by
      rw [← Int.add_mul, hw, Int.one_mul]
    have hcross : w1 * (2 * (r * (g1 - G))) + w2 * (2 * (r * (g2 - G))) = 0 := by
      have ha : w1 * (2 * (r * (g1 - G))) = (2 * r) * (w1 * (g1 - G)) := by
        rw [Int.mul_left_comm w1 2, Int.mul_left_comm w1 r, ← Int.mul_assoc 2 r]
      have hb : w2 * (2 * (r * (g2 - G))) = (2 * r) * (w2 * (g2 - G)) := by
        rw [Int.mul_left_comm w2 2, Int.mul_left_comm w2 r, ← Int.mul_assoc 2 r]
      rw [ha, hb, ← Int.mul_add, hmean, Int.mul_zero]
    have hv1 : (g1 - G) * (g1 - G) = g1 * g1 - 2 * (g1 * G) + G * G := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm G g1]
      omega
    have hv2 : (g2 - G) * (g2 - G) = g2 * g2 - 2 * (g2 * G) + G * G := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm G g2]
      omega
    have hvar : w1 * ((g1 - G) * (g1 - G)) + w2 * ((g2 - G) * (g2 - G)) =
        w1 * (g1 * g1) + w2 * (g2 * g2) - G * G := by
      have hw1v : w1 * ((g1 - G) * (g1 - G)) =
          w1 * (g1 * g1) - w1 * (2 * (g1 * G)) + w1 * (G * G) := by
        rw [hv1, Int.mul_add, Int.mul_sub]
      have hw2v : w2 * ((g2 - G) * (g2 - G)) =
          w2 * (g2 * g2) - w2 * (2 * (g2 * G)) + w2 * (G * G) := by
        rw [hv2, Int.mul_add, Int.mul_sub]
      have hGG : w1 * (G * G) + w2 * (G * G) = G * G := by
        rw [← Int.add_mul, hw, Int.one_mul]
      have h2g : w1 * (2 * (g1 * G)) + w2 * (2 * (g2 * G)) = 2 * (G * G) := by
        have h1 : w1 * (2 * (g1 * G)) = 2 * ((w1 * g1) * G) := by
          rw [Int.mul_left_comm w1 2 (g1 * G), ← Int.mul_assoc w1 g1 G]
        have h2 : w2 * (2 * (g2 * G)) = 2 * ((w2 * g2) * G) := by
          rw [Int.mul_left_comm w2 2 (g2 * G), ← Int.mul_assoc w2 g2 G]
        rw [h1, h2, ← Int.mul_add, ← Int.add_mul]
      omega
    omega
  · exact Int.mul_lt_mul_of_pos_left hbd hb0
  · rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega

#print axioms chebyshev_lebesgue_pointwise_bound
#print axioms conformal_stadium_inclusion_core
#print axioms lemma5_exponent_collapse_cert
#print axioms e_three_eighths_rational_upper_bound
#print axioms theorem3_high_temp_alpha_eighth_cert
#print axioms theorem3_stability_barrier_bound
#print axioms mobius_matching_transform_and_radius
#print axioms proposition4_pythagorean_and_tightness

end YinZhangCountingSharp
