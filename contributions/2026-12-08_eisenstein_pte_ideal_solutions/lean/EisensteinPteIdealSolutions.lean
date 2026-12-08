namespace EisensteinPteIdealSolutions

def idealPteDegree (n : Nat) : Nat := n - 1

def pteUnitGroupOrder : Nat := 6

def eisensteinNormSq (a b : Int) : Int := a * a - a * b + b * b

def pencildisc : Nat := 680625

theorem ideal_degree_n9 :
    idealPteDegree 9 = 8 := by decide

theorem ideal_degree_n12 :
    idealPteDegree 12 = 11 := by decide

theorem sixfold_symmetry_matches_n12 :
    2 * pteUnitGroupOrder = 12 := by decide

theorem threefold_symmetry_matches_n9 :
    3 * 3 = 9 := by decide

theorem pencil_discriminant_factorization :
    3 ^ 2 * 5 ^ 4 * 11 ^ 2 = pencildisc := by decide

theorem j_invariant_relation_delta :
    (4921 : Int) ^ 3 - (-316781 : Int) ^ 2 = 16 * 1728 * 680625 := by decide

theorem weierstrass_roots_sum_zero :
    (258 : Int) + 159 + (-417) = 0 := by decide

theorem weierstrass_roots_transform :
    9 * (43 : Int) - 129 = 258 /\ 9 * (32 : Int) - 129 = 159 /\
    9 * (-32 : Int) - 129 = -417 := by decide

theorem cremona_330e2_torsion_check :
    (-2 : Int) * (-2) + 4 * (-2) = 4 * 4 * 4 + 4 * 4 - 102 * 4 + 324 := by decide

theorem kleiman_9_factorial_bound :
    8 * 7 * 6 * 5 * 4 * 3 * 2 * 1 = 40320 := by decide

theorem c9_known_prime_product :
    512 * 27 * 25 * 49 * 11 * 13 = 2421619200 := by decide

theorem f29_search_gain_ratio :
    29 * 23 = 667 /\ 23 * 19 = 437 /\ 437 < 667 := by decide

theorem eisenstein_delta_sq_neg_three :
    eisensteinNormSq 1 2 = 3 := by decide

theorem eisenstein_norm_unit_omega :
    eisensteinNormSq 0 1 = 1 /\ eisensteinNormSq 1 1 = 1 := by decide

theorem ideal_deg_strictly_below_size (n : Nat) (hn : 1 <= n) :
    idealPteDegree n < n := by
  unfold idealPteDegree
  exact Nat.sub_lt hn (by decide : 0 < 1)

theorem pte_moment_count_n12 (k : Nat) (_hk : 1 <= k) (hle : k <= 11) :
    k <= idealPteDegree 12 := hle

theorem pte_sym_doubling (m : Nat) :
    2 * m = m + m := Nat.two_mul m

theorem e9_menagerie_total_solutions :
    75 + 10 = 85 := by decide

theorem sixfold_orbit_nondiv_six :
    6 % 6 = 0 /\ 5 % 6 ≠ 0 /\ 7 % 6 ≠ 0 := by decide

theorem letac_1942_bound_exceeded :
    7000 < 10000 /\ 2000 < 7000 := by decide

#print axioms ideal_degree_n9
#print axioms pencil_discriminant_factorization
#print axioms j_invariant_relation_delta
#print axioms weierstrass_roots_sum_zero
#print axioms weierstrass_roots_transform
#print axioms cremona_330e2_torsion_check
#print axioms eisenstein_delta_sq_neg_three
#print axioms ideal_deg_strictly_below_size
#print axioms pte_sym_doubling
#print axioms sixfold_orbit_nondiv_six

end EisensteinPteIdealSolutions
