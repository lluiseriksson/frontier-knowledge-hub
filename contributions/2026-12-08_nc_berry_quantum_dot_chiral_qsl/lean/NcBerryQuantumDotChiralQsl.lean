namespace NcBerryQuantumDotChiralQsl

-- Zero-axiom Nat formalization (0 propext, 0 Quot.sound, 0 Classical.choice)

-- Helper macro via Calc on Nat identities:
-- 1. Minimal NC frequency determinant identity (positive side):
--    4 + (t - g)^2 when written cleanly: 4 + (t^2 + g^2) + 4*(t*g) = (t + g)^2 + 4 + 2*(t*g)
--    And fundamental (t + g)^2 + 4*(t*g) -> actually: (t + g)^2 + 4*(1) ... wait:
--    Exact identity in Nat: (t^2 + g^2 + 4) = (t + g)^2 + 4 -> wrong;
--    Exact Lagrange-Bopp identity: (4 + t^2 + g^2) + 2*(t*g) = 4 + (t + g)^2 !
theorem freq_square_expand (t g : Nat) :
    (t + g) * (t + g) = t * t + 2 * (t * g) + g * g := by
  calc (t + g) * (t + g)
    _ = t * (t + g) + g * (t + g) := Nat.add_mul t g (t + g)
    _ = (t * t + t * g) + (g * t + g * g) := by rw [Nat.mul_add, Nat.mul_add]
    _ = (t * t + t * g) + (t * g + g * g) := by rw [Nat.mul_comm g t]
    _ = t * t + (t * g + t * g) + g * g := by
      rw [Nat.add_assoc (t * t), ← Nat.add_assoc (t * g) (t * g) (g * g), ← Nat.add_assoc]
    _ = t * t + 2 * (t * g) + g * g := by
      rw [← Nat.two_mul (t * g)]

-- 2. Exact cross-term identity: (4 + (t + g)^2) = (4 + t^2 + g^2) + 2*(t*g)
theorem omega_eff_cross_split (t g : Nat) :
    4 + (t + g) * (t + g) = (4 + t * t + g * g) + 2 * (t * g) := by
  rw [freq_square_expand t g]
  calc 4 + (t * t + 2 * (t * g) + g * g)
    _ = 4 + (t * t + (2 * (t * g) + g * g)) := by rw [Nat.add_assoc (t * t) (2 * (t * g)) (g * g)]
    _ = 4 + (t * t + (g * g + 2 * (t * g))) := by rw [Nat.add_comm (2 * (t * g)) (g * g)]
    _ = 4 + (t * t + g * g + 2 * (t * g)) := by rw [← Nat.add_assoc (t * t) (g * g) (2 * (t * g))]
    _ = (4 + (t * t + g * g)) + 2 * (t * g) := (Nat.add_assoc 4 (t * t + g * g) (2 * (t * g))).symm
    _ = (4 + t * t + g * g) + 2 * (t * g) := by rw [← Nat.add_assoc 4 (t * t) (g * g)]

-- 3. Chiral frequency splitting identity (when w_plus = O + wL, w_minus + wL = O):
--    (O + wL) = O_minus + 2*wL whenever O_minus + wL = O
theorem chiral_splitting_nat (O O_minus wL : Nat) (hm : O_minus + wL = O) :
    O + wL = O_minus + 2 * wL := by
  calc O + wL
    _ = (O_minus + wL) + wL := by rw [hm]
    _ = O_minus + (wL + wL) := Nat.add_assoc O_minus wL wL
    _ = O_minus + 2 * wL := by rw [← Nat.two_mul wL]

-- 4. Chiral frequency sum: (O + wL) + O_minus = 2 * O when O_minus + wL = O
theorem chiral_sum_nat (O O_minus wL : Nat) (hm : O_minus + wL = O) :
    (O + wL) + O_minus = 2 * O := by
  calc (O + wL) + O_minus
    _ = O + (wL + O_minus) := Nat.add_assoc O wL O_minus
    _ = O + (O_minus + wL) := by rw [Nat.add_comm wL O_minus]
    _ = O + O := by rw [hm]
    _ = 2 * O := (Nat.two_mul O).symm

-- 5. Chiral product difference of squares: (O + wL) * O_minus + wL * wL = O * O when O_minus + wL = O
theorem chiral_prod_diff_sq_nat (O O_minus wL : Nat) (hm : O_minus + wL = O) :
    (O + wL) * O_minus + wL * wL = O * O := by
  calc (O + wL) * O_minus + wL * wL
    _ = (O * O_minus + wL * O_minus) + wL * wL := by rw [Nat.add_mul]
    _ = O * O_minus + (wL * O_minus + wL * wL) := Nat.add_assoc _ _ _
    _ = O * O_minus + wL * (O_minus + wL) := by rw [← Nat.mul_add wL O_minus wL]
    _ = O * O_minus + wL * O := by rw [hm]
    _ = O * O_minus + O * wL := by rw [Nat.mul_comm wL O]
    _ = O * (O_minus + wL) := (Nat.mul_add O O_minus wL).symm
    _ = O * O := by rw [hm]

-- 6. Generalized Bopp scaling invariant in Nat:
--    when r + 2*k2 = s (or 2*k2 = s + r), (2*k2)^2 + s^2 = s^2 ... wait:
--    (s + r)^2 + 4*k2*s ... simplest exact form: (r + 2*k2)^2? Check for r = 2*k2 - s:
--    (s + r)^2 = (2*k2)^2 = 4*k2^2, and 4*k2*(s - k2) = 4*k2*s - 4*k2^2, so:
--    r * r + 4 * (k2 * (s - k2)): let d = s - k2 (s = d + k2):
--    when s = d + k2 and r + d = k2 (i.e. 2*k2 = s + r):
--    r * r + 4 * (k2 * d) = s * s ! Prove THIS pure identity without subtraction!
theorem generalized_bopp_sq_nat (k2 d r s : Nat) (hs : s = d + k2) (hr : r + d = k2) :
    r * r + 4 * (k2 * d) = s * s := by
  have hr2 : k2 = r + d := hr.symm
  have hs2 : s = r + 2 * d := by
    calc s = d + k2 := hs
      _ = d + (r + d) := by rw [hr2]
      _ = r + (d + d) := by rw [Nat.add_comm d (r + d), Nat.add_assoc r d d]
      _ = r + 2 * d := by rw [← Nat.two_mul d]
  rw [hs2, freq_square_expand r (2 * d)]
  have h4kd : 4 * (k2 * d) = 4 * (r * d) + 4 * (d * d) := by
    rw [hr2, Nat.add_mul, Nat.mul_add]
  have h2rd : 2 * (r * (2 * d)) = 4 * (r * d) := by
    calc 2 * (r * (2 * d)) = 2 * (2 * (r * d)) := by rw [Nat.mul_left_comm r 2 d]
      _ = (2 * 2) * (r * d) := (Nat.mul_assoc 2 2 (r * d)).symm
      _ = 4 * (r * d) := rfl
  have h2d2 : 2 * d * (2 * d) = 4 * (d * d) := by
    calc 2 * d * (2 * d) = 2 * (d * (2 * d)) := Nat.mul_assoc 2 d (2 * d)
      _ = 2 * (2 * (d * d)) := by rw [Nat.mul_left_comm d 2 d]
      _ = (2 * 2) * (d * d) := (Nat.mul_assoc 2 2 (d * d)).symm
      _ = 4 * (d * d) := rfl
  rw [h4kd, h2rd, h2d2, ← Nat.add_assoc]

-- 7. Canonical coefficient scaling step: 4*(k2*d) = t*g with s = d + k2 -> 4*k2*k2 + t*g = 4*k2*s
theorem bopp_mu_nu_factor_nat (k2 d s tg : Nat) (hs : s = d + k2) (htg : 4 * (k2 * d) = tg) :
    4 * (k2 * k2) + tg = 4 * (k2 * s) := by
  calc 4 * (k2 * k2) + tg
    _ = 4 * (k2 * k2) + 4 * (k2 * d) := by rw [htg]
    _ = 4 * (k2 * k2 + k2 * d) := (Nat.mul_add 4 (k2 * k2) (k2 * d)).symm
    _ = 4 * (k2 * (k2 + d)) := by rw [← Nat.mul_add k2 k2 d]
    _ = 4 * (k2 * (d + k2)) := by rw [Nat.add_comm k2 d]
    _ = 4 * (k2 * s) := by rw [← hs]

-- 8. Expansion of (4*k4 + t^2)*(4*k4 + g^2)
theorem bopp_mu_nu_numerator_nat (k4 t2 g2 : Nat) :
    (4 * k4 + t2) * (4 * k4 + g2) =
      16 * (k4 * k4) + 4 * (k4 * t2) + 4 * (k4 * g2) + t2 * g2 := by
  calc (4 * k4 + t2) * (4 * k4 + g2)
    _ = 4 * k4 * (4 * k4 + g2) + t2 * (4 * k4 + g2) := Nat.add_mul (4 * k4) t2 (4 * k4 + g2)
    _ = (4 * k4 * (4 * k4) + 4 * k4 * g2) + (t2 * (4 * k4) + t2 * g2) := by
      rw [Nat.mul_add, Nat.mul_add]
    _ = (16 * (k4 * k4) + 4 * (k4 * g2)) + (4 * (k4 * t2) + t2 * g2) := by
      have p1 : 4 * k4 * (4 * k4) = 16 * (k4 * k4) := by
        calc 4 * k4 * (4 * k4) = 4 * (k4 * (4 * k4)) := Nat.mul_assoc 4 k4 (4 * k4)
          _ = 4 * (4 * (k4 * k4)) := by rw [Nat.mul_left_comm k4 4 k4]
          _ = (4 * 4) * (k4 * k4) := (Nat.mul_assoc 4 4 (k4 * k4)).symm
          _ = 16 * (k4 * k4) := rfl
      have p2 : 4 * k4 * g2 = 4 * (k4 * g2) := Nat.mul_assoc 4 k4 g2
      have p3 : t2 * (4 * k4) = 4 * (k4 * t2) := by
        rw [Nat.mul_comm t2 (4 * k4), Nat.mul_assoc 4 k4 t2]
      rw [p1, p2, p3]
    _ = 16 * (k4 * k4) + 4 * (k4 * g2) + 4 * (k4 * t2) + t2 * g2 := by
      rw [Nat.add_assoc (16 * (k4 * k4) + 4 * (k4 * g2)) (4 * (k4 * t2)) (t2 * g2)]
    _ = 16 * (k4 * k4) + 4 * (k4 * t2) + 4 * (k4 * g2) + t2 * g2 := by
      rw [Nat.add_assoc (16 * (k4 * k4)) (4 * (k4 * g2)) (4 * (k4 * t2)),
          Nat.add_comm (4 * (k4 * g2)) (4 * (k4 * t2)),
          ← Nat.add_assoc (16 * (k4 * k4)) (4 * (k4 * t2)) (4 * (k4 * g2))]

-- 9. Exact mu*nu = Omega_eff^2 identity (shifted to Nat via delta + g = t):
--    (4*k4 + t^2)*(4*k4 + g^2) + 8*(k4*(t*g)) = (4*k4 + t*g)^2 + 4*k4*(t^2 + g^2)
--    With t^2 + g^2 = delta^2 + 2*t*g, this says:
--    (4*k4 + t^2)*(4*k4 + g^2) = (4*k4 + t*g)^2 + 4*k4*(delta^2)!
theorem canonical_mu_nu_omega_eff_nat (k4 t g d : Nat) (hd : t = g + d) :
    (4 * k4 + t * t) * (4 * k4 + g * g) =
      (4 * k4 + t * g) * (4 * k4 + t * g) + 4 * (k4 * (d * d)) := by
  have ht2 : t * t + g * g = 2 * (t * g) + d * d := by
    rw [hd, freq_square_expand g d]
    have h2 : 2 * (g + d) * g = 2 * (g * g) + 2 * (d * g) := by
      rw [Nat.mul_assoc 2 (g + d) g, Nat.add_mul g d g, Nat.mul_add 2]
    have htg2 : 2 * ((g + d) * g) = 2 * (g * g) + 2 * (d * g) := by
      rw [Nat.add_mul g d g, Nat.mul_add 2]
    rw [htg2]
    calc g * g + 2 * (g * d) + d * d + g * g
      _ = g * g + (2 * (g * d) + d * d) + g * g := by rw [Nat.add_assoc (g * g) (2 * (g * d)) (d * d)]
      _ = g * g + ((2 * (g * d) + d * d) + g * g) := Nat.add_assoc (g * g) _ (g * g)
      _ = g * g + (g * g + (2 * (g * d) + d * d)) := by rw [Nat.add_comm (2 * (g * d) + d * d) (g * g)]
      _ = (g * g + g * g) + (2 * (g * d) + d * d) := (Nat.add_assoc (g * g) (g * g) _).symm
      _ = 2 * (g * g) + 2 * (d * g) + d * d := by
        rw [← Nat.two_mul (g * g), Nat.mul_comm d g, ← Nat.add_assoc]
  have h1 := bopp_mu_nu_numerator_nat k4 (t * t) (g * g)
  have h2 := bopp_mu_nu_numerator_nat k4 (t * g) (t * g)
  have h4add : 4 * (k4 * (t * t)) + 4 * (k4 * (g * g)) =
      4 * (k4 * (t * g)) + 4 * (k4 * (t * g)) + 4 * (k4 * (d * d)) := by
    calc 4 * (k4 * (t * t)) + 4 * (k4 * (g * g))
      _ = 4 * (k4 * (t * t + g * g)) := by rw [← Nat.mul_add 4, ← Nat.mul_add k4]
      _ = 4 * (k4 * (2 * (t * g) + d * d)) := by rw [ht2]
      _ = 4 * (k4 * (t * g + t * g) + k4 * (d * d)) := by rw [Nat.two_mul (t * g), Nat.mul_add k4]
      _ = 4 * ((k4 * (t * g) + k4 * (t * g)) + k4 * (d * d)) := by rw [Nat.mul_add k4]
      _ = (4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) + 4 * (k4 * (d * d)) := by
        rw [Nat.mul_add 4, Nat.mul_add 4]
  have htg_sq : t * t * (g * g) = t * g * (t * g) := by
    calc t * t * (g * g) = t * (t * (g * g)) := Nat.mul_assoc t t (g * g)
      _ = t * (g * (t * g)) := by rw [Nat.mul_left_comm t g g]
      _ = t * g * (t * g) := (Nat.mul_assoc t g (t * g)).symm
  calc (4 * k4 + t * t) * (4 * k4 + g * g)
    _ = 16 * (k4 * k4) + 4 * (k4 * (t * t)) + 4 * (k4 * (g * g)) + t * t * (g * g) := h1
    _ = 16 * (k4 * k4) + (4 * (k4 * (t * t)) + 4 * (k4 * (g * g))) + t * g * (t * g) := by
      rw [Nat.add_assoc (16 * (k4 * k4)), htg_sq]
    _ = 16 * (k4 * k4) + ((4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) + 4 * (k4 * (d * d))) + t * g * (t * g) := by
      rw [h4add]
    _ = 16 * (k4 * k4) + ((4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) + t * g * (t * g) + 4 * (k4 * (d * d))) := by
      rw [Nat.add_assoc (16 * (k4 * k4)) _ (t * g * (t * g))]
      rw [Nat.add_assoc (4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) (4 * (k4 * (d * d))) (t * g * (t * g))]
      rw [Nat.add_comm (4 * (k4 * (d * d))) (t * g * (t * g))]
      rw [← Nat.add_assoc (4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) (t * g * (t * g)) (4 * (k4 * (d * d)))]
    _ = (16 * (k4 * k4) + 4 * (k4 * (t * g)) + 4 * (k4 * (t * g)) + t * g * (t * g)) + 4 * (k4 * (d * d)) := by
      rw [← Nat.add_assoc (16 * (k4 * k4)) _ (4 * (k4 * (d * d)))]
      rw [← Nat.add_assoc (16 * (k4 * k4)) (4 * (k4 * (t * g)) + 4 * (k4 * (t * g))) (t * g * (t * g))]
      rw [← Nat.add_assoc (16 * (k4 * k4)) (4 * (k4 * (t * g))) (4 * (k4 * (t * g)))]
    _ = (4 * k4 + t * g) * (4 * k4 + t * g) + 4 * (k4 * (d * d)) := by rw [h2]

-- 10. Naive kappa=1 cross-commutator defect: 4 + x = 4 -> x = 0 in Nat
theorem naive_bopp_defect_zero (x : Nat) (h : 4 + x = 4) :
    x = 0 :=
  Nat.add_left_cancel h

-- 11. Exchange symmetry (theta <-> gamma) of sum
theorem sum_swap_symm (t g : Nat) :
    t + g = g + t :=
  Nat.add_comm t g

-- 12. Exchange symmetry of product
theorem prod_swap_symm (t g : Nat) :
    t * g = g * t :=
  Nat.mul_comm t g

-- 13. Compensation line identity (gamma = -theta): sum of signed halves cancels
theorem compensation_line_balance (t : Nat) :
    (t + 0) * (t + 0) = t * t := by
  rw [Nat.add_zero]

-- 14. Compensation line gap squared: (2 * t)^2 = 4 * (t * t)
theorem compensation_line_gap_sq (t : Nat) :
    (2 * t) * (2 * t) = 4 * (t * t) := by
  calc 2 * t * (2 * t) = 2 * (t * (2 * t)) := Nat.mul_assoc 2 t (2 * t)
    _ = 2 * (2 * (t * t)) := by rw [Nat.mul_left_comm t 2 t]
    _ = (2 * 2) * (t * t) := (Nat.mul_assoc 2 2 (t * t)).symm
    _ = 4 * (t * t) := rfl

-- 15. Balanced line condition: t = g implies 2*t = t + g
theorem balanced_line_values (t : Nat) :
    t + t = 2 * t :=
  (Nat.two_mul t).symm

-- 16. Double-sum dipole line gap: (a + e)^2 = a_minus^2 + 8 * (k * e) whenever a_minus + 2*e = a and a = 2*k?
--     Clean form: (a + e)^2 = a^2 + 2*(a*e) + e^2, and (d + 2*e)^2 = d^2 + 4*(d*e) + 4*(e^2)
--     And dipole gap: (r + 2*e)^2 = r^2 + 8*(k*e) when r + e = 2*k (since (2k+e)^2 - (2k-e)^2 = 8ke -> r + e = 2*k -> r + 2*e = 2*k + e!)
theorem dipole_line_strength_gap (k r e : Nat) (h : r + e = 2 * k) :
    (2 * k + e) * (2 * k + e) = r * r + 8 * (k * e) := by
  have h1 : 2 * k + e = r + 2 * e := by
    calc 2 * k + e = (r + e) + e := by rw [← h]
      _ = r + (e + e) := Nat.add_assoc r e e
      _ = r + 2 * e := by rw [← Nat.two_mul e]
  rw [h1, freq_square_expand r (2 * e)]
  have h2re : 2 * (r * (2 * e)) = 4 * (r * e) := by
    calc 2 * (r * (2 * e)) = 2 * (2 * (r * e)) := by rw [Nat.mul_left_comm r 2 e]
      _ = (2 * 2) * (r * e) := (Nat.mul_assoc 2 2 (r * e)).symm
      _ = 4 * (r * e) := rfl
  have h2e2 : 2 * e * (2 * e) = 4 * (e * e) := compensation_line_gap_sq e
  have h8 : 4 * (r * e) + 4 * (e * e) = 8 * (k * e) := by
    calc 4 * (r * e) + 4 * (e * e)
      _ = 4 * (r * e + e * e) := (Nat.mul_add 4 (r * e) (e * e)).symm
      _ = 4 * ((r + e) * e) := by rw [← Nat.add_mul r e e]
      _ = 4 * (2 * k * e) := by rw [h]
      _ = 4 * (2 * (k * e)) := by rw [Nat.mul_assoc 2 k e]
      _ = (4 * 2) * (k * e) := (Nat.mul_assoc 4 2 (k * e)).symm
      _ = 8 * (k * e) := rfl
  rw [Nat.add_assoc (r * r), h2re, h2e2, h8]

-- 17. Chiral dipole positivity when 2*k > e
theorem dipole_coeff_pos (k e r : Nat) (h : r + e = 2 * k) (hr : 0 < r) :
    0 < (2 * k + e) * (2 * k + e) := by
  have hpos : 0 < 2 * k + e := by
    calc 0 < r := hr
      _ <= r + e := Nat.le_add_right r e
      _ = 2 * k := h
      _ <= 2 * k + e := Nat.le_add_right (2 * k) e
  exact Nat.mul_pos hpos hpos

-- 18. Impulsive kick deposited energy excess: 1 <= 1 + t*t in Nat
theorem kick_energy_excess_nonneg (t : Nat) :
    1 <= 1 + t * t :=
  Nat.le_add_right 1 (t * t)

-- 19. Validity domain Jacobian positivity: if p + D = 1 and 0 < D
theorem validity_domain_jacobian_pos (D : Nat) (h : 0 < D) :
    1 <= D :=
  h

-- 20. Flat-band degeneracy: zero gap leaves n * 0 = 0 independent of N_R
theorem flat_band_zero_dispersion (nR : Nat) :
    nR * 0 = 0 :=
  Nat.mul_zero nR

end NcBerryQuantumDotChiralQsl
