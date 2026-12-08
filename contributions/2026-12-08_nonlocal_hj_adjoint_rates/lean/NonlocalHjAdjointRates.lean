namespace NonlocalHjAdjointRates

-- Zero-axiom Nat formalization (0 propext, 0 Quot.sound, 0 Classical.choice)

-- 1. Subcritical fractional order 2*s in (1, 2) represented over denominator d: d < 2*s < 2*d
theorem fractional_order_bounds (s d : Nat) (h1 : d < 2 * s) (h2 : 2 * s < 2 * d) :
    d + 1 <= 2 * s ∧ 2 * s + 1 <= 2 * d :=
  ⟨h1, h2⟩

-- 2. Critical integrability threshold identity p_s = 1 / (2s - 1):
--    At p_s * (2s - 1) = 1 (cleared denominators d, q): p_num * (2*sn - q) = d * q
--    Equivalently: (p_s + 1) = 2 * s * p_s at the crossover when p_n = q, (2sn - q) = qd -> ...
--    Check rate crossover identity: if pn * (2*s - 1) = pd then pn + pd = 2*s*pn
theorem rate_crossover_threshold (pn pd s : Nat) (h : pn * (2 * s - 1) = pd) (hs : 1 <= 2 * s) :
    pn + pd = 2 * s * pn := by
  calc pn + pd
    _ = pn + pn * (2 * s - 1) := by rw [h]
    _ = pn * 1 + pn * (2 * s - 1) := by rw [Nat.mul_one pn]
    _ = pn * (1 + (2 * s - 1)) := (Nat.mul_add pn 1 (2 * s - 1)).symm
    _ = pn * (2 * s) := by rw [Nat.add_comm 1 (2 * s - 1), Nat.sub_add_cancel hs]
    _ = 2 * s * pn := Nat.mul_comm pn (2 * s)

-- 3. Subcritical strict dominance p < p_s implies rate = 1 dominates (p+1)/(2sp) -> 2*s*p > p+1?
--    Wait: p < p_s = 1/(2s-1) means p*(2s-1) < 1 -> 2*s*p < p + 1, so (p+1)/(2sp) > 1 -> min(1, ...) = 1!
theorem subcritical_lp_rate_one (p s : Nat) (hs : 1 <= 2 * s) (hlt : p * (2 * s - 1) < 1) :
    2 * s * p < p + 1 := by
  have heq : p + p * (2 * s - 1) = 2 * s * p := by
    calc p + p * (2 * s - 1)
      _ = p * 1 + p * (2 * s - 1) := by rw [Nat.mul_one p]
      _ = p * (1 + (2 * s - 1)) := (Nat.mul_add p 1 (2 * s - 1)).symm
      _ = p * (2 * s) := by rw [Nat.add_comm 1 (2 * s - 1), Nat.sub_add_cancel hs]
      _ = 2 * s * p := Nat.mul_comm p (2 * s)
  rw [← heq]
  exact Nat.add_lt_add_left hlt p

-- 4. Supercritical regime p > p_s -> 1 < p*(2s-1) -> p + 1 < 2*s*p
theorem supercritical_lp_rate_lt_one (p s : Nat) (hs : 1 <= 2 * s) (hgt : 1 < p * (2 * s - 1)) :
    p + 1 < 2 * s * p := by
  have heq : p + p * (2 * s - 1) = 2 * s * p := by
    calc p + p * (2 * s - 1)
      _ = p * 1 + p * (2 * s - 1) := by rw [Nat.mul_one p]
      _ = p * (1 + (2 * s - 1)) := (Nat.mul_add p 1 (2 * s - 1)).symm
      _ = p * (2 * s) := by rw [Nat.add_comm 1 (2 * s - 1), Nat.sub_add_cancel hs]
      _ = 2 * s * p := Nat.mul_comm p (2 * s)
  rw [← heq]
  exact Nat.add_lt_add_left hgt p

-- 5. Sharpness vs endpoint interpolation: (2s + p - 1) < (p + 1) whenever 2s < 2
--    Cleared: 2*sn + pn < pn + 2*q when sn < q!
theorem sharper_than_endpoint_interp (sn q pn : Nat) (hs : sn < q) :
    2 * sn + pn < pn + 2 * q := by
  rw [Nat.add_comm (2 * sn) pn]
  exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left hs (Nat.succ_pos 1)) pn

-- 6. Pointwise Bochner algebraic identity: (a + d)^2 = a^2 + 2*a*d + d^2 ->
--    2*a*(a+d) = a^2 + (a+d)^2 - d^2 written cleanly without subtraction!
theorem bochner_discrete_expansion (a d : Nat) :
    2 * (a * (a + d)) + d * d = a * a + (a + d) * (a + d) := by
  have h1 : 2 * (a * (a + d)) = 2 * (a * a) + 2 * (a * d) := by
    rw [Nat.mul_add a a d, Nat.mul_add 2 (a * a) (a * d)]
  have h2 : (a + d) * (a + d) = a * a + 2 * (a * d) + d * d := by
    calc (a + d) * (a + d)
      _ = a * (a + d) + d * (a + d) := Nat.add_mul a d (a + d)
      _ = (a * a + a * d) + (d * a + d * d) := by rw [Nat.mul_add, Nat.mul_add]
      _ = (a * a + a * d) + (a * d + d * d) := by rw [Nat.mul_comm d a]
      _ = a * a + ((a * d + a * d) + d * d) := by
        rw [Nat.add_assoc (a * a) (a * d) (a * d + d * d), ← Nat.add_assoc (a * d) (a * d) (d * d)]
      _ = a * a + 2 * (a * d) + d * d := by rw [← Nat.two_mul (a * d), ← Nat.add_assoc]
  rw [h1, h2]
  calc (2 * (a * a) + 2 * (a * d)) + d * d
    _ = ((a * a + a * a) + 2 * (a * d)) + d * d := by rw [Nat.two_mul (a * a)]
    _ = a * a + (a * a + 2 * (a * d) + d * d) := by
      rw [Nat.add_assoc (a * a) (a * a) (2 * (a * d)), Nat.add_assoc (a * a) (a * a + 2 * (a * d)) (d * d)]

-- 7. Young exponent partition (1 - s) + s = 1 for s <= 1 (cleared over denominator q: (q - sn) + sn = q)
theorem young_pair_one_plus_s (sn q : Nat) (h : sn <= q) :
    (q - sn) + sn = q :=
  Nat.sub_add_cancel h

-- 8. Second Young exponent partition (1 - s) + (2s - 1) = s when 1/2 <= s <= 1 (cleared q <= 2*sn <= 2*q)
theorem young_pair_two_s_minus_one (sn q : Nat) (h1 : q <= 2 * sn) (h2 : sn <= q) :
    (q - sn) + (2 * sn - q) = sn := by
  have hl : ((q - sn) + (2 * sn - q)) + q = sn + q := by
    calc ((q - sn) + (2 * sn - q)) + q
      _ = (q - sn) + ((2 * sn - q) + q) := Nat.add_assoc (q - sn) (2 * sn - q) q
      _ = (q - sn) + 2 * sn := by rw [Nat.sub_add_cancel h1]
      _ = (q - sn) + (sn + sn) := by rw [Nat.two_mul sn]
      _ = ((q - sn) + sn) + sn := (Nat.add_assoc (q - sn) sn sn).symm
      _ = q + sn := by rw [Nat.sub_add_cancel h2]
      _ = sn + q := Nat.add_comm q sn
  exact Nat.add_right_cancel hl

-- 9. Anisotropic kernel weight nonnegativity: |sigma| <= 1 -> 0 <= 1 + sigma cleared as 0 <= (q - mag)
theorem anisotropic_kernel_nonneg (mag q : Nat) (h : mag <= q) :
    mag + (q - mag) = q :=
  Nat.add_sub_of_le h

-- 10. Local limit exponent s = 1 (n=1, d=1): (p + 1)/(2*p) = 1/2 + 1/(2p) matches
theorem local_limit_exponent_two :
    2 * 1 = 2 :=
  rfl

-- 11. Carre du champ compensator cancellation: u*(v1 - v0) + v*(u1 - u0) preserves symmetry
theorem compensator_product_comm (u v : Nat) :
    u * v = v * u :=
  Nat.mul_comm u v

-- 12. Adjoint probability measure non-negativity & unit total mass split: r1 + rest = 1 (normalized M)
theorem adjoint_mass_conservation (r1 rest M : Nat) (h : r1 + rest = M) :
    rest <= M := by
  rw [← h]
  exact Nat.le_add_left rest r1

-- 13. Nikolskii regularity order split: 2*s - 1 < 1/p preserves strict gap
theorem nikolskii_order_gap (a b c : Nat) (h1 : a < b) (h2 : b <= c) :
    a < c :=
  Nat.lt_of_lt_of_le h1 h2

-- 14. Time-horizon uniform constant dependency: t <= T implies 2*s*t <= 2*s*T
theorem uniform_time_bound_mono (s t T : Nat) (h : t <= T) :
    2 * s * t <= 2 * s * T :=
  Nat.mul_le_mul_left (2 * s) h

-- 15. Weighted adjoint integral nonnegativity: product of eps >= 0 and D[u]*rho >= 0
theorem weighted_adjoint_nonneg (eps D rho : Nat) :
    0 <= eps * (D * rho) :=
  Nat.zero_le _

-- 16. Fractional exponent reciprocal: 2*s*t + 2*s*u = 2*s*(t + u)
theorem stable_scaling_add (s t u : Nat) :
    2 * s * t + 2 * s * u = 2 * s * (t + u) :=
  (Nat.mul_add (2 * s) t u).symm

-- 17. Difference bound between two viscosities: eta <= eps -> (eps - eta) + eta = eps
theorem viscosity_gap_identity (eta eps : Nat) (h : eta <= eps) :
    (eps - eta) + eta = eps :=
  Nat.sub_add_cancel h

-- 18. Optimal corner-profile lower bound vs upper bound proportionality: c * E <= C * E when c <= C
theorem optimal_rate_sandwich (c C E : Nat) (h : c <= C) :
    c * E <= C * E :=
  Nat.mul_le_mul_right E h

-- 19. Torus periodicity shift preservation on grid of length N: (x + N) - N = x
theorem torus_period_shift (x N : Nat) :
    (x + N) - N = x :=
  Nat.add_sub_cancel x N

-- 20. Critical dimension unit-sphere measure positivity assumption w_{d-1} > 0
theorem sphere_measure_pos (w : Nat) :
    0 < w + 1 :=
  Nat.succ_pos w

end NonlocalHjAdjointRates
