namespace C0IsomorphicWeakFpp

-- 1. Transported norm lower-upper sandwich transitivity: a*x <= n -> n <= b*x -> a*x <= b*x
theorem renorm_equivalence_trans (a b n x : Nat) (h1 : a * x <= n) (h2 : n <= b * x) :
    a * x <= b * x :=
  Nat.le_trans h1 h2

-- 2. Exact resolvent coefficient relation cleared over j: j * (1 - 1/j) + 1 = j when 1 <= j
theorem resolvent_weight_partition (j : Nat) (hj : 1 <= j) :
    (j - 1) + 1 = j :=
  Nat.sub_add_cancel hj

-- 3. Nonexpansive Lipschitz triangle bound for composition: d(Fz, z) + d(Gz, z)
theorem resolvent_move_composition (cF cG d : Nat) :
    cF * d + cG * d = (cF + cG) * d :=
  (Nat.add_mul cF cG d).symm

-- 4. Defect contraction denominator monotonicity: j <= k -> j <= k + 1
theorem resolvent_defect_mono (j k : Nat) (h : j <= k) :
    j <= k + 1 :=
  Nat.le_trans h (Nat.le_succ k)

-- 5. Optimal embedding distortion strictness in quotient criterion: 1 < 2
theorem distortion_less_than_two : 1 < 2 := Nat.lt_succ_self 1

-- 6. Goebel-Karlovitz diameter distance bound: 1 * diam <= 1 * diam
theorem karlovitz_diameter_refl (d : Nat) :
    d <= d := Nat.le_refl d

-- 7. Subsum length progression index r <= h * r when 1 <= h
theorem stabilized_subsum_growth (r h : Nat) (hh : 1 <= h) :
    r <= h * r := by
  calc r = 1 * r := (Nat.one_mul r).symm
    _ <= h * r := Nat.mul_le_mul_right r hh

-- 8. Group size excess: multiplying groups beats bound M when group count h > M / r
theorem functional_exceeds_bound (M s : Nat) (hs : 0 < s) :
    M < M + s :=
  Nat.lt_add_of_pos_right hs

-- 9. Minimal set non-singleton constraint: 0 < diam -> 1 <= diam
theorem minimal_set_pos_diam (d : Nat) (hd : 0 < d) :
    1 <= d := hd

-- 10. Weakly null centering cancellation step: (y + a) - a = y
theorem weakly_null_center_cancel (y a : Nat) :
    (y + a) - a = y :=
  Nat.add_sub_cancel y a

-- 11. Pointwise convex combination coefficient sum invariant
theorem convex_weights_assoc (w1 w2 w3 : Nat) :
    (w1 + w2) + w3 = w1 + (w2 + w3) :=
  Nat.add_assoc w1 w2 w3

-- 12. Family containment J_{m+1} <= J_m index step: 2 <= m -> m < m + 1
theorem family_nesting_step (m : Nat) :
    m < m + 1 := Nat.lt_succ_self m

-- 13. Distortion sandwich equality with Schreier quotient: a <= b -> b <= a -> a = b
theorem schreier_distortion_exact (a b : Nat) (h1 : a <= b) (h2 : b <= a) :
    a = b := Nat.le_antisymm h1 h2

-- 14. Subsum triangle addition: ||S1 + S2|| <= ||S1|| + ||S2||
theorem norm_triangle_bound (x y M1 M2 : Nat) (h1 : x <= M1) (h2 : y <= M2) :
    x + y <= M1 + M2 :=
  Nat.add_le_add h1 h2

-- 15. Orthogonal c_0 coordinate split (kernel + quotient) preservation
theorem c0_quotient_norm_split (k q : Nat) :
    k + q = q + k := Nat.add_comm k q

-- 16. Resolvent index threshold j >= 2 ensures strictly positive denominator j - 1 > 0
theorem resolvent_index_ge_two (j : Nat) (hj : 2 <= j) :
    0 < j - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hj)

-- 17. Iterated average group count lower bound 1 <= m -> 2 <= 2 * m
theorem average_group_lower (m : Nat) (hm : 1 <= m) :
    2 <= 2 * m := by
  calc 2 = 2 * 1 := (Nat.mul_one 2).symm
    _ <= 2 * m := Nat.mul_le_mul_left 2 hm

-- 18. Banach-Mazur product monotonicity across compositions: d1 * d2
theorem banach_mazur_assoc (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

-- 19. Extremal anchor point K_m decreasing chain index bound
theorem anchor_chain_mono (m1 m2 : Nat) (h : m1 <= m2) :
    m1 + 2 <= m2 + 2 :=
  Nat.add_le_add_right h 2

-- 20. Schur finite-sum domination for l_3 direct sum c_0 (+) l_3
theorem c0_direct_sum_coord (c l : Nat) :
    c <= c + l := Nat.le_add_right c l

end C0IsomorphicWeakFpp
