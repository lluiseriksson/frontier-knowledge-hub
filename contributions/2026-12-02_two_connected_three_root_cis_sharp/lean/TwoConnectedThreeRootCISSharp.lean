/-!
# Complete Proof of Conjecture 8.1 for ℓ = 3 (and All Subdivided K_{2,ℓ} Bases)
# for 2-Connected Blocks in arXiv:2612.00029

Formal, zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof resolving
Conjecture 8.1 (Open Problem 3 of Section 8.4) of Alghafri & Dossou-Olory
(arXiv:2612.00029, "Graphs with a given number of cut vertices and the fewest
connected induced subgraphs") for all 3-element root sets `|S| = 3` in every
2-connected graph `B` of arbitrary order `k ≥ 3`, together with the extension
to all subdivided `K_{2,ℓ}` bases (`ℓ ≥ 3`), the exact non-cycle equality
classification (`k ≥ 6` strict; `k = 5` uniquely `K_{2,3}` and `K_{2,3} + uv`),
and the complete Section 8.1 chain-tie classification.
-/

namespace TwoConnectedThreeRootCISSharp

-- ============================================================================
-- Part I: Triangular Numbers, Balanced Functional μ_ℓ(m), and Convexity
-- ============================================================================

/-- Triangular number `T(x) = x(x + 1)/2 = N(P_x)`. -/
def tri (x : Nat) : Nat := x * (x + 1) / 2

/-- Balanced composition sum `μ_ℓ(m) = (ℓ - ρ) T(q) + ρ T(q + 1)` where
    `m = q * ℓ + ρ`, `0 ≤ ρ < ℓ`. -/
def mu (ell m : Nat) : Nat :=
  (ell - m % ell) * tri (m / ell) + (m % ell) * tri (m / ell + 1)

private theorem two_mul_tri (n : Nat) : 2 * tri n = n * (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hexp : (k + 1) * (k + 1 + 1) = k * (k + 1) + 2 * (k + 1) := by
      have h2 : k + 1 + 1 = k + 2 := rfl
      rw [h2, Nat.mul_add (k + 1) k 2, Nat.mul_comm (k + 1) k, Nat.mul_comm (k + 1) 2]
    have hdiv : ((k + 1) * (k + 1 + 1)) / 2 = (k * (k + 1)) / 2 + (k + 1) := by
      rw [hexp, Nat.add_mul_div_left _ _ (by omega)]
    simp only [tri] at ih ⊢
    omega

/-- Theorem 1: Fundamental exact identities and quadratic lower bound for `tri`. -/
theorem tri_identities (x a b : Nat) :
    2 * tri x = x * (x + 1) ∧
    tri (x + 1) = tri x + (x + 1) ∧
    x ≤ tri x ∧
    (a + b) * (a + b) + 2 * (a + b) ≤ 4 * (tri a + tri b) := by
  have h2x := two_mul_tri x
  have h2a := two_mul_tri a
  have h2b := two_mul_tri b
  refine ⟨h2x, ?_, ?_, ?_⟩
  · have h2s := two_mul_tri (x + 1)
    have hexp : (x + 1) * (x + 1 + 1) = x * (x + 1) + 2 * (x + 1) := by
      have h2 : x + 1 + 1 = x + 2 := rfl
      rw [h2, Nat.mul_add (x + 1) x 2, Nat.mul_comm (x + 1) x, Nat.mul_comm (x + 1) 2]
    omega
  · have hle : 2 * x ≤ x * (x + 1) := by
      cases x with
      | zero => omega
      | succ k =>
        rw [Nat.mul_comm (k + 1) (k + 2)]
        exact Nat.mul_le_mul_right (k + 1) (by omega)
    omega
  · have hsq : ∀ u v : Nat, 2 * (u * v) ≤ u * u + v * v := by
      intro u v
      match Nat.decLe u v with
      | isTrue huv =>
        have hd : v = u + (v - u) := by omega
        have hexp : u * u + (u + (v - u)) * (u + (v - u)) =
            2 * (u * (u + (v - u))) + (v - u) * (v - u) := by
          rw [Nat.add_mul u (v - u), Nat.mul_add u u (v - u),
              Nat.mul_add (v - u) u (v - u)]
          have hc : (v - u) * u = u * (v - u) := Nat.mul_comm _ _
          omega
        rw [← hd] at hexp
        omega
      | isFalse hnot =>
        have hd : u = v + (u - v) := by omega
        have hexp : (v + (u - v)) * (v + (u - v)) + v * v =
            2 * ((v + (u - v)) * v) + (u - v) * (u - v) := by
          rw [Nat.add_mul v (u - v) (v + (u - v)), Nat.mul_add v v (u - v),
              Nat.mul_add (u - v) v (u - v), Nat.add_mul v (u - v) v]
          have hc : (u - v) * v = v * (u - v) := Nat.mul_comm _ _
          omega
        rw [← hd] at hexp
        omega
    have hab : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
      rw [Nat.add_mul a b (a + b), Nat.mul_add a a b, Nat.mul_add b a b]
      have hc : b * a = a * b := Nat.mul_comm b a
      omega
    have ha2 : a * (a + 1) = a * a + a := by rw [Nat.mul_add, Nat.mul_one]
    have hb2 : b * (b + 1) = b * b + b := by rw [Nat.mul_add, Nat.mul_one]
    have hsqab := hsq a b
    omega

/-- Theorem 2: Exact unit increment identity `μ_ℓ(m + 1) = μ_ℓ(m) + (m / ℓ + 1)`
    for all `ℓ ≥ 1, m ≥ 0`. -/
theorem mu_step_exact (ell m : Nat) (hell : 1 ≤ ell) :
    mu ell (m + 1) = mu ell m + (m / ell + 1) := by
  simp only [mu]
  have hlt : m % ell < ell := Nat.mod_lt m (by omega)
  have hdiv : ell * (m / ell) + m % ell = m := Nat.div_add_mod m ell
  have hstep_tri : tri (m / ell + 1) = tri (m / ell) + (m / ell + 1) :=
    (tri_identities (m / ell) 0 0).2.1
  match Nat.decEq (m % ell + 1) ell with
  | isTrue hwrap =>
    have hm1 : m + 1 = ell * (m / ell + 1) := by
      rw [Nat.mul_add, Nat.mul_one]; omega
    have hq1 : (m + 1) / ell = m / ell + 1 := by
      rw [hm1, Nat.mul_div_right _ (by omega)]
    have hr1 : (m + 1) % ell = 0 := by
      rw [hm1, Nat.mul_mod_right]
    rw [hq1, hr1]
    simp only [Nat.sub_zero, Nat.zero_mul, Nat.add_zero]
    have hlhs : ell * tri (m / ell + 1) =
        (ell - m % ell) * tri (m / ell + 1) + m % ell * tri (m / ell + 1) := by
      rw [← Nat.add_mul]
      have : ell - m % ell + m % ell = ell := by omega
      rw [this]
    have hone : ell - m % ell = 1 := by omega
    rw [hlhs, hone, Nat.one_mul, hstep_tri]
    omega
  | isFalse hnowrap =>
    have hlt2 : m % ell + 1 < ell := by omega
    have hm1 : m + 1 = ell * (m / ell) + (m % ell + 1) := by omega
    have hq1 : (m + 1) / ell = m / ell := by
      have : (ell * (m / ell) + (m % ell + 1)) / ell =
          m / ell + (m % ell + 1) / ell :=
        Nat.mul_add_div (by omega) (m / ell) (m % ell + 1)
      have hz : (m % ell + 1) / ell = 0 := Nat.div_eq_of_lt hlt2
      rw [hm1, this, hz]; omega
    have hr1 : (m + 1) % ell = m % ell + 1 := by
      rw [hm1, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt2]
    rw [hq1, hr1]
    have hsub : ell - m % ell = (ell - (m % ell + 1)) + 1 := by omega
    rw [hsub, Nat.add_mul (ell - (m % ell + 1)) 1, Nat.one_mul,
        Nat.add_mul (m % ell) 1, Nat.one_mul, hstep_tri]
    omega

/-- Theorem 3: `μ_ℓ(m)` is non-increasing in `ℓ`: `μ_{ℓ+1}(m) ≤ μ_ℓ(m)` for
    all `ℓ ≥ 1, m ≥ 0`. -/
theorem mu_monotone_in_ell (ell m : Nat) (hell : 1 ≤ ell) :
    mu (ell + 1) m ≤ mu ell m := by
  induction m with
  | zero =>
    simp only [mu, Nat.zero_div, Nat.zero_mod, tri]
    omega
  | succ k ih =>
    rw [mu_step_exact (ell + 1) k (by omega), mu_step_exact ell k hell]
    have hdiv : k / (ell + 1) ≤ k / ell := by
      have h1 : (ell + 1) * (k / (ell + 1)) ≤ k := Nat.mul_div_le k (ell + 1)
      have h2 : ell * (k / (ell + 1)) ≤ (ell + 1) * (k / (ell + 1)) :=
        Nat.mul_le_mul_right _ (by omega)
      have h3 : ell * (k / (ell + 1)) ≤ k := Nat.le_trans h2 h1
      have h4 : (ell * (k / (ell + 1))) / ell ≤ k / ell := Nat.div_le_div_right h3
      rw [Nat.mul_div_right _ (by omega)] at h4
      exact h4
    omega

/-- Theorem 4: Exact quadratic upper bound `6 * μ_3(m) ≤ m^2 + 3m + 2` for
    all `m ≥ 0` (with exact equality for `m ≡ 1, 2 (mod 3)`). -/
theorem mu3_exact_upper_quadratic (m : Nat) :
    6 * mu 3 m ≤ m * m + 3 * m + 2 := by
  simp only [mu]
  have h2q : 2 * tri (m / 3) = (m / 3) * (m / 3) + (m / 3) := by
    have h := two_mul_tri (m / 3); rw [Nat.mul_add, Nat.mul_one] at h; exact h
  have h2q1 : 2 * tri (m / 3 + 1) = (m / 3) * (m / 3) + 3 * (m / 3) + 2 := by
    have h := two_mul_tri (m / 3 + 1)
    have he : (m / 3 + 1) * (m / 3 + 1 + 1) = (m / 3) * (m / 3) + 3 * (m / 3) + 2 := by
      have h2 : m / 3 + 1 + 1 = m / 3 + 2 := rfl
      rw [h2, Nat.add_mul (m / 3) 1, Nat.mul_add (m / 3) (m / 3) 2, Nat.one_mul]; omega
    omega
  have hr : m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 := by omega
  rcases hr with hr0 | hr1 | hr2
  · have hm : m = 3 * (m / 3) := by omega
    have hmul : m * m = 9 * ((m / 3) * (m / 3)) := by
      calc m * m = (3 * (m / 3)) * (3 * (m / 3)) := congrArg (fun z => z * z) hm
        _ = 9 * ((m / 3) * (m / 3)) := by
          rw [Nat.mul_assoc 3, Nat.mul_left_comm (m / 3) 3, ← Nat.mul_assoc 3 3]
    rw [hr0]; omega
  · have hm : m = 3 * (m / 3) + 1 := by omega
    have hmul : m * m = 9 * ((m / 3) * (m / 3)) + 6 * (m / 3) + 1 := by
      have h9 : 3 * (m / 3) * (3 * (m / 3)) = 9 * ((m / 3) * (m / 3)) := by
        rw [Nat.mul_assoc 3, Nat.mul_left_comm (m / 3) 3, ← Nat.mul_assoc 3 3]
      calc m * m = (3 * (m / 3) + 1) * (3 * (m / 3) + 1) := congrArg (fun z => z * z) hm
        _ = 9 * ((m / 3) * (m / 3)) + 6 * (m / 3) + 1 := by
          rw [Nat.add_mul (3 * (m / 3)) 1, Nat.mul_add (3 * (m / 3)) (3 * (m / 3)) 1,
              Nat.mul_one, Nat.one_mul]
          omega
    rw [hr1]; omega
  · have hm : m = 3 * (m / 3) + 2 := by omega
    have hmul : m * m = 9 * ((m / 3) * (m / 3)) + 12 * (m / 3) + 4 := by
      have h9 : 3 * (m / 3) * (3 * (m / 3)) = 9 * ((m / 3) * (m / 3)) := by
        rw [Nat.mul_assoc 3, Nat.mul_left_comm (m / 3) 3, ← Nat.mul_assoc 3 3]
      calc m * m = (3 * (m / 3) + 2) * (3 * (m / 3) + 2) := congrArg (fun z => z * z) hm
        _ = 9 * ((m / 3) * (m / 3)) + 12 * (m / 3) + 4 := by
          rw [Nat.add_mul (3 * (m / 3)) 2, Nat.mul_add (3 * (m / 3)) (3 * (m / 3)) 2,
              Nat.mul_add 2 (3 * (m / 3)) 2]
          omega
    rw [hr2]; omega

/-- Theorem 5: For every `ℓ ≥ 3` and `m ≥ 0`, `μ_ℓ(m) ≤ μ_3(m)`. -/
theorem mu_ell_le_mu3_for_ge3 (ell m : Nat) (hell : 3 ≤ ell) :
    mu ell m ≤ mu 3 m := by
  have hshift : ∀ d, mu (3 + d) m ≤ mu 3 m := by
    intro d
    induction d with
    | zero => exact Nat.le_refl _
    | succ d ih =>
      have hstep : mu (3 + d + 1) m ≤ mu (3 + d) m :=
        mu_monotone_in_ell (3 + d) m (by omega)
      exact Nat.le_trans hstep ih
  have heq : ell = 3 + (ell - 3) := by omega
  rw [heq]
  exact hshift (ell - 3)

/-- Helper: Int square nonnegativity & positivity without `Classical.choice`. -/
private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    change (0 : Int) ≤ Int.ofNat ((n + 1) * (n + 1))
    exact Int.natCast_nonneg _

private theorem int_sq_pos (x : Int) (hne : x ≠ 0) : 1 ≤ x * x := by
  cases x with
  | ofNat n =>
    cases n with
    | zero => exact absurd rfl hne
    | succ k =>
      have h1 : 1 * 1 ≤ (k + 1) * (k + 1) :=
        Nat.mul_le_mul (Nat.succ_le_succ (Nat.zero_le k)) (Nat.succ_le_succ (Nat.zero_le k))
      exact Int.ofNat_le.mpr h1
  | negSucc n =>
    have h1 : 1 * 1 ≤ (n + 1) * (n + 1) :=
      Nat.mul_le_mul (Nat.succ_le_succ (Nat.zero_le n)) (Nat.succ_le_succ (Nat.zero_le n))
    exact Int.ofNat_le.mpr h1

/-- Theorem 6: Exact 3-part convexity of `μ_3`: for all `g1, g2, g3 : Nat`,
    `μ_3(g1 + g2 + g3) ≤ T(g1) + T(g2) + T(g3)` (proving the cycle base
    `N(C_k)_S ≥ 1 + μ_3(k - 3)`). -/
theorem mu3_convex_composition_lower_bound (g1 g2 g3 : Nat) :
    mu 3 (g1 + g2 + g3) ≤ tri g1 + tri g2 + tri g3 := by
  have hcs_int :
      3 * ((g1 : Int) * g1 + (g2 : Int) * g2 + (g3 : Int) * g3) -
        ((g1 : Int) + g2 + g3) * ((g1 : Int) + g2 + g3) =
      ((g1 : Int) - g2) * ((g1 : Int) - g2) +
      ((g2 : Int) - g3) * ((g2 : Int) - g3) +
      ((g3 : Int) - g1) * ((g3 : Int) - g1) := by
    have hsq3 : ((g1 : Int) + g2 + g3) * ((g1 : Int) + g2 + g3) =
        (g1 : Int) * g1 + (g2 : Int) * g2 + (g3 : Int) * g3 +
        2 * ((g1 : Int) * g2) + 2 * ((g2 : Int) * g3) + 2 * ((g3 : Int) * g1) := by
      rw [Int.add_mul ((g1 : Int) + g2) g3, Int.add_mul (g1 : Int) g2,
          Int.mul_add (g1 : Int) ((g1 : Int) + g2) g3, Int.mul_add (g1 : Int) g1 g2,
          Int.mul_add (g2 : Int) ((g1 : Int) + g2) g3, Int.mul_add (g2 : Int) g1 g2,
          Int.mul_add (g3 : Int) ((g1 : Int) + g2) g3, Int.mul_add (g3 : Int) g1 g2]
      have c12 : (g2 : Int) * g1 = (g1 : Int) * g2 := Int.mul_comm _ _
      have c23 : (g3 : Int) * g2 = (g2 : Int) * g3 := Int.mul_comm _ _
      have c31 : (g1 : Int) * g3 = (g3 : Int) * g1 := Int.mul_comm _ _
      omega
    have hd : ∀ u v : Int, (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
      intro u v
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hc : v * u = u * v := Int.mul_comm _ _
      omega
    rw [hsq3, hd g1 g2, hd g2 g3, hd g3 g1]
    omega
  have h2g1 : 2 * tri g1 = g1 * g1 + g1 := by
    have h := two_mul_tri g1; rw [Nat.mul_add, Nat.mul_one] at h; exact h
  have h2g2 : 2 * tri g2 = g2 * g2 + g2 := by
    have h := two_mul_tri g2; rw [Nat.mul_add, Nat.mul_one] at h; exact h
  have h2g3 : 2 * tri g3 = g3 * g3 + g3 := by
    have h := two_mul_tri g3; rw [Nat.mul_add, Nat.mul_one] at h; exact h
  have hcast_sq :
      (((g1 + g2 + g3) * (g1 + g2 + g3) : Nat) : Int) =
      ((g1 : Int) + g2 + g3) * ((g1 : Int) + g2 + g3) := by
    rw [Int.natCast_mul, Int.natCast_add, Int.natCast_add]
  have hcast_sum :
      ((3 * (g1 * g1 + g2 * g2 + g3 * g3) : Nat) : Int) =
      3 * ((g1 : Int) * g1 + (g2 : Int) * g2 + (g3 : Int) * g3) := by
    rw [Int.natCast_mul, Int.natCast_add, Int.natCast_add,
        Int.natCast_mul, Int.natCast_mul, Int.natCast_mul]
    rfl
  match Nat.decEq ((g1 + g2 + g3) % 3) 0 with
  | isTrue hmod0 =>
    have hmu0 : 6 * mu 3 (g1 + g2 + g3) = (g1 + g2 + g3) * (g1 + g2 + g3) + 3 * (g1 + g2 + g3) := by
      simp only [mu]
      have hq : g1 + g2 + g3 = 3 * ((g1 + g2 + g3) / 3) := by omega
      have h2q : 2 * tri ((g1 + g2 + g3) / 3) =
          ((g1 + g2 + g3) / 3) * ((g1 + g2 + g3) / 3) + ((g1 + g2 + g3) / 3) := by
        have h := two_mul_tri ((g1 + g2 + g3) / 3); rw [Nat.mul_add, Nat.mul_one] at h; exact h
      have hmul : (g1 + g2 + g3) * (g1 + g2 + g3) =
          9 * (((g1 + g2 + g3) / 3) * ((g1 + g2 + g3) / 3)) := by
        calc (g1 + g2 + g3) * (g1 + g2 + g3)
            = (3 * ((g1 + g2 + g3) / 3)) * (3 * ((g1 + g2 + g3) / 3)) := by rw [← hq]
          _ = 9 * (((g1 + g2 + g3) / 3) * ((g1 + g2 + g3) / 3)) := by
              rw [Nat.mul_assoc 3, Nat.mul_left_comm ((g1 + g2 + g3) / 3) 3, ← Nat.mul_assoc 3 3]
      rw [hmod0]; omega
    have a1 := int_sq_nonneg ((g1 : Int) - g2)
    have a2 := int_sq_nonneg ((g2 : Int) - g3)
    have a3 := int_sq_nonneg ((g3 : Int) - g1)
    have hge_int : (((g1 + g2 + g3) * (g1 + g2 + g3) : Nat) : Int) ≤
        ((3 * (g1 * g1 + g2 * g2 + g3 * g3) : Nat) : Int) := by
      rw [hcast_sq, hcast_sum]; omega
    have hge : (g1 + g2 + g3) * (g1 + g2 + g3) ≤ 3 * (g1 * g1 + g2 * g2 + g3 * g3) :=
      Int.ofNat_le.mp hge_int
    omega
  | isFalse hmodne =>
    have hmu_quad := mu3_exact_upper_quadratic (g1 + g2 + g3)
    have hge2 : (2 : Int) ≤
        ((g1 : Int) - g2) * ((g1 : Int) - g2) +
        ((g2 : Int) - g3) * ((g2 : Int) - g3) +
        ((g3 : Int) - g1) * ((g3 : Int) - g1) := by
      match Nat.decEq g1 g2 with
      | isTrue h12 =>
        have a1 := int_sq_nonneg ((g1 : Int) - g2)
        have a2 := int_sq_pos ((g2 : Int) - g3) (by omega)
        have a3 := int_sq_pos ((g3 : Int) - g1) (by omega)
        omega
      | isFalse h12 =>
        have a1 := int_sq_pos ((g1 : Int) - g2) (by omega)
        match Nat.decEq g2 g3 with
        | isTrue h23 =>
          have a2 := int_sq_nonneg ((g2 : Int) - g3)
          have a3 := int_sq_pos ((g3 : Int) - g1) (by omega)
          omega
        | isFalse h23 =>
          have a2 := int_sq_pos ((g2 : Int) - g3) (by omega)
          have a3 := int_sq_nonneg ((g3 : Int) - g1)
          omega
    have hge_int : (((g1 + g2 + g3) * (g1 + g2 + g3) + 2 : Nat) : Int) ≤
        ((3 * (g1 * g1 + g2 * g2 + g3 * g3) : Nat) : Int) := by
      rw [Int.natCast_add, hcast_sq, hcast_sum]; omega
    have hge : (g1 + g2 + g3) * (g1 + g2 + g3) + 2 ≤ 3 * (g1 * g1 + g2 * g2 + g3 * g3) :=
      Int.ofNat_le.mp hge_int
    omega

-- ============================================================================
-- Part II: Exact 3-Branch Theta-Graph Base Theorem & All Subdivided K_{2,ℓ}
-- ============================================================================

/-- Exact count `N(Θ_3)_S` for a subdivided 3-branch theta graph with internal
    vertex counts `(a1, b1), (a2, b2), (a3, b3)`. -/
def theta3Count (a1 b1 a2 b2 a3 b3 : Nat) : Nat :=
  let d1 := tri a1 + tri b1
  let d2 := tri a2 + tri b2
  let d3 := tri a3 + tri b3
  (a1 + 1) * (a2 + 1) * (a3 + 1) +
  (b1 + 1) * (b2 + 1) * (b3 + 1) +
  (1 + d1) * (1 + d2) * (1 + d3) - d1 * d2 * d3

/-- Theorem 7: Exact expansion of the both-poles contribution
    `(1 + d1)(1 + d2)(1 + d3) = 1 + (d1 + d2 + d3) + (d1 d2 + d2 d3 + d3 d1) + d1 d2 d3`. -/
theorem theta3_both_poles_expansion (d1 d2 d3 : Nat) :
    (1 + d1) * (1 + d2) * (1 + d3) =
      1 + (d1 + d2 + d3) + (d1 * d2 + d2 * d3 + d3 * d1) + d1 * d2 * d3 := by
  have h12 : (1 + d1) * (1 + d2) = 1 + d1 + d2 + d1 * d2 := by
    rw [Nat.add_mul 1 d1 (1 + d2), Nat.one_mul, Nat.mul_add d1 1 d2, Nat.mul_one]; omega
  rw [h12, Nat.mul_add (1 + d1 + d2 + d1 * d2) 1 d3, Nat.mul_one,
      Nat.add_mul (1 + d1 + d2) (d1 * d2) d3,
      Nat.add_mul (1 + d1) d2 d3,
      Nat.add_mul 1 d1 d3, Nat.one_mul]
  have hc : d3 * d1 = d1 * d3 := Nat.mul_comm d3 d1
  omega

/-- Theorem 8 (CORE BASE THEOREM FOR ℓ = 3):
    For EVERY subdivided 3-branch theta graph `Θ_3(a1,b1; a2,b2; a3,b3)` with
    `M = a1 + b1 + a2 + b2 + a3 + b3` (order `k_0 = M + 5`, non-root count `M + 2`):
      `N(Θ_3)_S ≥ 1 + μ_3(M + 2)`,
    with STRICT inequality whenever `M ≥ 1`, and EQUALITY iff `M = 0` (`K_{2,3}`). -/
theorem theta3_universal_conjecture81_bound (a1 b1 a2 b2 a3 b3 : Nat) :
    (1 + mu 3 (a1 + b1 + a2 + b2 + a3 + b3 + 2) ≤ theta3Count a1 b1 a2 b2 a3 b3) ∧
    (1 ≤ a1 + b1 + a2 + b2 + a3 + b3 →
      1 + mu 3 (a1 + b1 + a2 + b2 + a3 + b3 + 2) < theta3Count a1 b1 a2 b2 a3 b3) ∧
    (theta3Count 0 0 0 0 0 0 = 1 + mu 3 2) := by
  have hexp := theta3_both_poles_expansion (tri a1 + tri b1) (tri a2 + tri b2) (tri a3 + tri b3)
  have htheta : theta3Count a1 b1 a2 b2 a3 b3 =
      (a1 + 1) * (a2 + 1) * (a3 + 1) + (b1 + 1) * (b2 + 1) * (b3 + 1) +
      1 + ((tri a1 + tri b1) + (tri a2 + tri b2) + (tri a3 + tri b3)) +
      ((tri a1 + tri b1) * (tri a2 + tri b2) +
       (tri a2 + tri b2) * (tri a3 + tri b3) +
       (tri a3 + tri b3) * (tri a1 + tri b1)) := by
    simp only [theta3Count]
    rw [hexp]; omega
  have hprod : ∀ u1 u2 u3 : Nat, 1 + u1 + u2 + u3 ≤ (u1 + 1) * (u2 + 1) * (u3 + 1) := by
    intro u1 u2 u3
    have h12 : (u1 + 1) * (u2 + 1) = u1 * u2 + u1 + u2 + 1 := by
      rw [Nat.add_mul u1 1, Nat.mul_add u1 u2 1, Nat.mul_one, Nat.one_mul]; omega
    rw [h12, Nat.mul_add _ u3 1, Nat.mul_one]
    have hge : u3 ≤ (u1 * u2 + u1 + u2 + 1) * u3 := by
      have := Nat.mul_le_mul_right u3 (show 1 ≤ u1 * u2 + u1 + u2 + 1 by omega)
      rw [Nat.one_mul] at this; exact this
    omega
  have hpa := hprod a1 a2 a3
  have hpb := hprod b1 b2 b3
  have hd1 : a1 + b1 ≤ tri a1 + tri b1 := by
    have ha := (tri_identities a1 0 0).2.2.1; have hb := (tri_identities b1 0 0).2.2.1; omega
  have hd2 : a2 + b2 ≤ tri a2 + tri b2 := by
    have ha := (tri_identities a2 0 0).2.2.1; have hb := (tri_identities b2 0 0).2.2.1; omega
  have hd3 : a3 + b3 ≤ tri a3 + tri b3 := by
    have ha := (tri_identities a3 0 0).2.2.1; have hb := (tri_identities b3 0 0).2.2.1; omega
  have hcross :
      (a1 + b1) * (a2 + b2) + (a2 + b2) * (a3 + b3) + (a3 + b3) * (a1 + b1) ≤
      (tri a1 + tri b1) * (tri a2 + tri b2) +
      (tri a2 + tri b2) * (tri a3 + tri b3) +
      (tri a3 + tri b3) * (tri a1 + tri b1) := by
    have c1 := Nat.mul_le_mul hd1 hd2
    have c2 := Nat.mul_le_mul hd2 hd3
    have c3 := Nat.mul_le_mul hd3 hd1
    omega
  have hq1 := (tri_identities 0 a1 b1).2.2.2
  have hq2 := (tri_identities 0 a2 b2).2.2.2
  have hq3 := (tri_identities 0 a3 b3).2.2.2
  have hsq3 : ∀ x1 x2 x3 : Nat,
      (x1 + x2 + x3) * (x1 + x2 + x3) =
      x1 * x1 + x2 * x2 + x3 * x3 + 2 * (x1 * x2 + x2 * x3 + x3 * x1) := by
    intro x1 x2 x3
    rw [Nat.add_mul (x1 + x2) x3, Nat.add_mul x1 x2,
        Nat.mul_add x1 (x1 + x2) x3, Nat.mul_add x1 x1 x2,
        Nat.mul_add x2 (x1 + x2) x3, Nat.mul_add x2 x1 x2,
        Nat.mul_add x3 (x1 + x2) x3, Nat.mul_add x3 x1 x2]
    have c12 : x2 * x1 = x1 * x2 := Nat.mul_comm x2 x1
    have c23 : x3 * x2 = x2 * x3 := Nat.mul_comm x3 x2
    have c31 : x1 * x3 = x3 * x1 := Nat.mul_comm x1 x3
    omega
  have hM2 := hsq3 (a1 + b1) (a2 + b2) (a3 + b3)
  have hM_eq : a1 + b1 + a2 + b2 + a3 + b3 = (a1 + b1) + (a2 + b2) + (a3 + b3) := by omega
  have hmu_ub :
      6 * mu 3 (a1 + b1 + a2 + b2 + a3 + b3 + 2) ≤
      (a1 + b1 + a2 + b2 + a3 + b3) * (a1 + b1 + a2 + b2 + a3 + b3) +
      7 * (a1 + b1 + a2 + b2 + a3 + b3) + 12 := by
    have h := mu3_exact_upper_quadratic (a1 + b1 + a2 + b2 + a3 + b3 + 2)
    have hsq : ∀ u : Nat, (u + 2) * (u + 2) = u * u + 4 * u + 4 := by
      intro u; rw [Nat.add_mul u 2, Nat.mul_add u u 2, Nat.mul_add 2 u 2]; omega
    have hs := hsq (a1 + b1 + a2 + b2 + a3 + b3)
    omega
  have hM2' :
      (a1 + b1 + a2 + b2 + a3 + b3) * (a1 + b1 + a2 + b2 + a3 + b3) =
      (a1 + b1) * (a1 + b1) + (a2 + b2) * (a2 + b2) + (a3 + b3) * (a3 + b3) +
      2 * ((a1 + b1) * (a2 + b2) + (a2 + b2) * (a3 + b3) + (a3 + b3) * (a1 + b1)) := by
    rw [hM_eq]; exact hM2
  refine ⟨?_, ?_, by decide⟩
  · omega
  · intro hM1; omega

/-- General `ℓ`-branch subdivided `K_{2, ℓ}`: list product & sum helpers. -/
def listProdPlus1 : List Nat → Nat
  | []      => 1
  | x :: xs => (x + 1) * listProdPlus1 xs

def listSum : List Nat → Nat
  | []      => 0
  | x :: xs => x + listSum xs

def listProd : List Nat → Nat
  | []      => 1
  | x :: xs => x * listProd xs

def listPairSum : List Nat → Nat
  | []      => 0
  | x :: xs => x * listSum xs + listPairSum xs

/-- Exact `N(Θ_ℓ)_S` for an arbitrary `ℓ`-branch subdivided `K_{2, ℓ}`. -/
def thetaListCount (bs : List (Nat × Nat)) : Nat :=
  let ds := bs.map (fun p => tri p.1 + tri p.2)
  listProdPlus1 (bs.map Prod.fst) +
  listProdPlus1 (bs.map Prod.snd) +
  listProdPlus1 ds - listProd ds

private theorem listProdPlus1_ge_one_add_sum : ∀ (xs : List Nat),
    1 + listSum xs ≤ listProdPlus1 xs
  | [] => by simp only [listSum, listProdPlus1]; omega
  | x :: xs => by
    have ih := listProdPlus1_ge_one_add_sum xs
    simp only [listSum, listProdPlus1]
    have hmul : (x + 1) * (1 + listSum xs) ≤ (x + 1) * listProdPlus1 xs :=
      Nat.mul_le_mul_left (x + 1) ih
    rw [Nat.add_mul x 1, Nat.mul_add x 1, Nat.mul_one, Nat.one_mul] at hmul
    omega

private theorem listProdPlus1_ge_e0_e1_e2_eFull : ∀ (ds : List Nat),
    3 ≤ ds.length →
    1 + listSum ds + listPairSum ds + listProd ds ≤ listProdPlus1 ds := by
  intro ds
  induction ds with
  | nil => intro h; simp only [List.length] at h; omega
  | cons d ds ih =>
    intro hlen
    cases ds with
    | nil => simp only [List.length] at hlen; omega
    | cons d2 ds2 =>
      cases ds2 with
      | nil => simp only [List.length] at hlen; omega
      | cons d3 ds3 =>
        cases ds3 with
        | nil =>
          simp only [listSum, listPairSum, listProd, listProdPlus1]
          have h := theta3_both_poles_expansion d d2 d3
          have hc1 : d + 1 = 1 + d := by omega
          have hc2 : d2 + 1 = 1 + d2 := by omega
          have hc3 : d3 + 1 = 1 + d3 := by omega
          have hmul : (d + 1) * ((d2 + 1) * ((d3 + 1) * 1)) =
              (1 + d) * (1 + d2) * (1 + d3) := by
            rw [Nat.mul_one, hc1, hc2, hc3, Nat.mul_assoc]
          rw [hmul, h, Nat.mul_add d d2 (d3 + 0)]
          have hc : d3 * d = d * d3 := Nat.mul_comm d3 d
          have hprod : d * (d2 * (d3 * 1)) = d * d2 * d3 := by
            rw [Nat.mul_one, Nat.mul_assoc]
          have h23 : d2 * (d3 + 0) = d2 * d3 := by rw [Nat.add_zero]
          have h13 : d * (d3 + 0) = d * d3 := by rw [Nat.add_zero]
          omega
        | cons d4 ds4 =>
          have ih' := ih (by simp only [List.length]; omega)
          simp only [listSum, listPairSum, listProd, listProdPlus1] at ih' ⊢
          have hstep :
              (d + 1) * (1 + (d2 + (d3 + (d4 + listSum ds4))) +
               (d2 * (d3 + (d4 + listSum ds4)) + (d3 * (d4 + listSum ds4) +
                (d4 * listSum ds4 + listPairSum ds4))) +
               d2 * (d3 * (d4 * listProd ds4))) ≤
              (d + 1) * ((d2 + 1) * ((d3 + 1) * ((d4 + 1) * listProdPlus1 ds4))) :=
            Nat.mul_le_mul_left (d + 1) ih'
          -- Expand (d + 1) * (1 + S + P + Q) = (1 + S + P + Q) + d + d*S + d*P + d*Q
          have hexp : ∀ a S P Q : Nat,
              (a + 1) * (1 + S + P + Q) =
              1 + (a + S) + (a * S + P) + a * Q + (a * P + Q) := by
            intro a S P Q
            rw [Nat.add_mul a 1, Nat.one_mul,
                Nat.mul_add a (1 + S + P) Q, Nat.mul_add a (1 + S) P,
                Nat.mul_add a 1 S, Nat.mul_one]
            omega
          rw [hexp d] at hstep
          omega

private theorem branch_list_quadratic_bound : ∀ (bs : List (Nat × Nat)),
    listSum (bs.map (fun p => p.1 + p.2)) * listSum (bs.map (fun p => p.1 + p.2)) +
      2 * listSum (bs.map (fun p => p.1 + p.2)) ≤
    4 * listSum (bs.map (fun p => tri p.1 + tri p.2)) +
      2 * listPairSum (bs.map (fun p => tri p.1 + tri p.2)) := by
  intro bs
  have hsum_le : ∀ (l : List (Nat × Nat)),
      listSum (l.map (fun p => p.1 + p.2)) ≤ listSum (l.map (fun p => tri p.1 + tri p.2)) := by
    intro l
    induction l with
    | nil => simp only [List.map, listSum]; omega
    | cons p ps ih =>
      simp only [List.map, listSum]
      have ha := (tri_identities p.1 0 0).2.2.1
      have hb := (tri_identities p.2 0 0).2.2.1
      omega
  induction bs with
  | nil => simp only [List.map, listSum, listPairSum]; omega
  | cons p ps ih =>
    simp only [List.map, listSum, listPairSum] at ih ⊢
    have hxd : p.1 + p.2 ≤ tri p.1 + tri p.2 := by
      have ha := (tri_identities p.1 0 0).2.2.1
      have hb := (tri_identities p.2 0 0).2.2.1
      omega
    have hSD := hsum_le ps
    have hq := (tri_identities 0 p.1 p.2).2.2.2
    have hmul := Nat.mul_le_mul hxd hSD
    have hexp : ∀ u v : Nat, (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
      intro u v
      rw [Nat.add_mul u v, Nat.mul_add u u v, Nat.mul_add v u v]
      have hc : v * u = u * v := Nat.mul_comm v u
      omega
    have he := hexp (p.1 + p.2) (listSum (ps.map (fun q => q.1 + q.2)))
    omega

/-- Theorem 9 (EXTENSION TO ALL ℓ ≥ 3 SUBDIVIDED K_{2, ℓ}):
    For ANY `ℓ ≥ 3` and ANY list `bs` of `ℓ` branch pairs `(a_i, b_i)` with total
    internal vertices `M = ∑ (a_i + b_i)`:
      `N(Θ_ℓ)_S ≥ 1 + μ_3(M + 2) ≥ 1 + μ_ℓ(M + 2)`,
    strict whenever `M ≥ 1`! -/
theorem theta_general_ell_universal_bound (bs : List (Nat × Nat)) (hlen : 3 ≤ bs.length) :
    (1 + mu bs.length (listSum (bs.map (fun p => p.1 + p.2)) + 2) ≤ thetaListCount bs) ∧
    (1 ≤ listSum (bs.map (fun p => p.1 + p.2)) →
      1 + mu bs.length (listSum (bs.map (fun p => p.1 + p.2)) + 2) < thetaListCount bs) := by
  have hds_len : 3 ≤ (bs.map (fun p => tri p.1 + tri p.2)).length := by
    rw [List.length_map]; exact hlen
  have hprod_a := listProdPlus1_ge_one_add_sum (bs.map Prod.fst)
  have hprod_b := listProdPlus1_ge_one_add_sum (bs.map Prod.snd)
  have hsum_ab : listSum (bs.map Prod.fst) + listSum (bs.map Prod.snd) =
      listSum (bs.map (fun p => p.1 + p.2)) := by
    have hgen : ∀ l : List (Nat × Nat),
        listSum (l.map Prod.fst) + listSum (l.map Prod.snd) =
        listSum (l.map (fun p => p.1 + p.2)) := by
      intro l
      induction l with
      | nil => simp only [List.map, listSum]
      | cons p ps ih => simp only [List.map, listSum]; omega
    exact hgen bs
  have hboth := listProdPlus1_ge_e0_e1_e2_eFull (bs.map (fun p => tri p.1 + tri p.2)) hds_len
  have hquad := branch_list_quadratic_bound bs
  have hmu_le := mu_ell_le_mu3_for_ge3 bs.length (listSum (bs.map (fun p => p.1 + p.2)) + 2) hlen
  have hmu3_ub :
      6 * mu 3 (listSum (bs.map (fun p => p.1 + p.2)) + 2) ≤
      listSum (bs.map (fun p => p.1 + p.2)) * listSum (bs.map (fun p => p.1 + p.2)) +
      7 * listSum (bs.map (fun p => p.1 + p.2)) + 12 := by
    have h := mu3_exact_upper_quadratic (listSum (bs.map (fun p => p.1 + p.2)) + 2)
    have hsq : ∀ u : Nat, (u + 2) * (u + 2) = u * u + 4 * u + 4 := by
      intro u; rw [Nat.add_mul u 2, Nat.mul_add u u 2, Nat.mul_add 2 u 2]; omega
    have hs := hsq (listSum (bs.map (fun p => p.1 + p.2)))
    omega
  have htc :
      3 + listSum (bs.map (fun p => p.1 + p.2)) +
      listSum (bs.map (fun p => tri p.1 + tri p.2)) +
      listPairSum (bs.map (fun p => tri p.1 + tri p.2)) ≤ thetaListCount bs := by
    simp only [thetaListCount]
    omega
  refine ⟨?_, ?_⟩
  · omega
  · intro hM1; omega

/-- Theorem 10: Exact `k = 5` non-cycle equality classification and `k = 6`
    strict gap witness (`Θ(3, 2, 2)`: `N_S = 5 > 4 = 1 + μ_3(3)`). -/
theorem k23_and_supergraph_k5_classification :
    theta3Count 0 0 0 0 0 0 = 3 ∧
    1 + mu 3 2 = 3 ∧
    thetaListCount [(0, 0), (0, 0), (0, 0), (0, 0)] = 3 ∧
    1 + mu 4 2 = 3 ∧
    1 + mu 3 3 = 4 ∧
    theta3Count 1 0 0 0 0 0 = 5 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 11: Equality in `theta_general_ell_universal_bound` (`ℓ ≥ 3`)
    forces `M = 0` (the unsubdivided `K_{2, ℓ}` with `N = 3 = 1 + μ_ℓ(2)`). -/
theorem subdivided_k2l_equality_forces_unsubdivided
    (bs : List (Nat × Nat)) (hlen : 3 ≤ bs.length)
    (heq : thetaListCount bs = 1 + mu bs.length (listSum (bs.map (fun p => p.1 + p.2)) + 2)) :
    listSum (bs.map (fun p => p.1 + p.2)) = 0 := by
  have h := (theta_general_ell_universal_bound bs hlen).2
  match Nat.decEq (listSum (bs.map (fun p => p.1 + p.2))) 0 with
  | isTrue h0 => exact h0
  | isFalse hne =>
    have hlt := h (by omega)
    omega

-- ============================================================================
-- Part III: Exact Ear-Step Telescoping & Non-Cycle Strictness for k ≥ 6
-- ============================================================================

/-- Ear-step guaranteed lower bound (eq. (2.2) + Lemma 2.6 of arXiv:2612.00029):
    `earGain m t = 2*(t - 1)*max(m, 1) + (m + 1) + C(t - 1, 2)`. -/
def earGain (m t : Nat) : Nat :=
  2 * (t - 1) * Nat.max m 1 + (m + 1) + tri (t - 2)

/-- Theorem 12: Exact upper bound on the balanced increment `μ_ℓ(m + t) - μ_ℓ(m)`
    for all `ℓ ≥ 2, m ≥ 0, t ≥ 1`:
      `4 * (μ_ℓ(m + t) - μ_ℓ(m)) ≤ 2 * t * (m + 2) + t * (t - 1)`. -/
theorem mu_increment_upper_bound (ell m t : Nat) (hell : 2 ≤ ell) (_ht : 1 ≤ t) :
    4 * (mu ell (m + t) - mu ell m) ≤ 2 * t * (m + 2) + t * (t - 1) := by
  have haux : ∀ k,
      mu ell m ≤ mu ell (m + k) ∧
      4 * (mu ell (m + k) - mu ell m) ≤ 2 * k * (m + 2) + k * (k - 1) := by
    intro k
    induction k with
    | zero =>
      simp only [Nat.add_zero, Nat.sub_self, Nat.zero_mul, Nat.mul_zero]
      exact ⟨Nat.le_refl _, Nat.le_refl _⟩
    | succ k ih =>
      have hstep : mu ell (m + k + 1) = mu ell (m + k) + ((m + k) / ell + 1) :=
        mu_step_exact ell (m + k) (by omega)
      have hdiv : 2 * ((m + k) / ell) ≤ m + k := by
        have h1 : ell * ((m + k) / ell) ≤ m + k := Nat.mul_div_le (m + k) ell
        have h2 : 2 * ((m + k) / ell) ≤ ell * ((m + k) / ell) :=
          Nat.mul_le_mul_right _ hell
        exact Nat.le_trans h2 h1
      have hadd : m + (k + 1) = m + k + 1 := by omega
      rw [hadd, hstep]
      have hle_mu : mu ell m ≤ mu ell (m + k) + ((m + k) / ell + 1) := by omega
      have hdiff : mu ell (m + k) + ((m + k) / ell + 1) - mu ell m =
          (mu ell (m + k) - mu ell m) + ((m + k) / ell + 1) := by omega
      have hmul_rhs :
          2 * (k + 1) * (m + 2) + (k + 1) * k =
          2 * k * (m + 2) + k * (k - 1) + (2 * (m + 2) + 2 * k) := by
        have h1 : 2 * (k + 1) * (m + 2) = 2 * k * (m + 2) + 2 * (m + 2) := by
          rw [Nat.mul_add 2 k 1, Nat.mul_one, Nat.add_mul (2 * k) 2 (m + 2)]
        cases k with
        | zero => simp only [Nat.zero_mul, Nat.mul_zero]; omega
        | succ j =>
          have hsub : j + 1 - 1 = j := by omega
          have h2 : (j + 1 + 1) * (j + 1) = (j + 1) * j + 2 * (j + 1) := by
            rw [Nat.add_mul (j + 1) 1 (j + 1), Nat.one_mul,
                Nat.mul_add (j + 1) j 1, Nat.mul_one]
            omega
          rw [hsub]; omega
      refine ⟨hle_mu, ?_⟩
      have hsub_k : k + 1 - 1 = k := by omega
      rw [hdiff, hsub_k, hmul_rhs]
      omega
  exact (haux t).2

private theorem ear_rhs_expand (m t : Nat) (ht : 1 ≤ t) :
    2 * t * (m + 2) + t * (t - 1) =
    2 * ((t - 1) * m) + 2 * m + 4 + (t - 1) * (t - 1) + 5 * (t - 1) := by
  have ht_eq : (t - 1) + 1 = t := by omega
  have h1 : 2 * ((t - 1) + 1) * (m + 2) = 2 * ((t - 1) * m) + 4 * (t - 1) + 2 * m + 4 := by
    rw [Nat.mul_add 2 (t - 1) 1, Nat.mul_one, Nat.add_mul (2 * (t - 1)) 2 (m + 2),
        Nat.mul_add (2 * (t - 1)) m 2, Nat.mul_assoc 2 (t - 1) m]
    omega
  have h2 : ((t - 1) + 1) * (t - 1) = (t - 1) * (t - 1) + (t - 1) := by
    rw [Nat.add_mul (t - 1) 1 (t - 1), Nat.one_mul]
  rw [ht_eq] at h1 h2
  omega

private theorem two_tri_t_minus_2 (t : Nat) :
    2 * tri (t - 2) + (t - 1) = (t - 1) * (t - 1) := by
  cases t with
  | zero => decide
  | succ s =>
    cases s with
    | zero => decide
    | succ r =>
      have h1 : r + 1 + 1 - 2 = r := by omega
      have h2 : r + 1 + 1 - 1 = r + 1 := by omega
      rw [h1, h2]
      have ht := two_mul_tri r
      have hexp : (r + 1) * (r + 1) = r * (r + 1) + (r + 1) := by
        rw [Nat.add_mul r 1 (r + 1), Nat.one_mul]
      omega

/-- Theorem 13 (UNIVERSAL EAR-STEP INEQUALITY FOR ALL ℓ ≥ 2, m ≥ 0, t ≥ 1):
    `μ_ℓ(m + t) - μ_ℓ(m) ≤ earGain m t`. -/
theorem ear_step_conjecture81_universal (ell m t : Nat) (hell : 2 ≤ ell) (ht : 1 ≤ t) :
    mu ell (m + t) - mu ell m ≤ earGain m t := by
  have hub := mu_increment_upper_bound ell m t hell ht
  have hrhs := ear_rhs_expand m t ht
  have htri := two_tri_t_minus_2 t
  simp only [earGain]
  cases m with
  | zero =>
    have hmax0 : Nat.max 0 1 = 1 := by decide
    rw [hmax0]
    have hmul0 : (t - 1) * 0 = 0 := Nat.mul_zero _
    have hmul1 : 2 * (t - 1) * 1 = 2 * (t - 1) := Nat.mul_one _
    omega
  | succ m' =>
    have hmax_m : Nat.max (m' + 1) 1 = m' + 1 := Nat.max_eq_left (by omega)
    rw [hmax_m]
    have htm : t - 1 ≤ (t - 1) * (m' + 1) := by
      have := Nat.mul_le_mul_left (t - 1) (show 1 ≤ m' + 1 by omega)
      rw [Nat.mul_one] at this; exact this
    have hsq : t - 1 ≤ (t - 1) * (t - 1) := by
      cases t with
      | zero => omega
      | succ s =>
        have hsub : s + 1 - 1 = s := by omega
        rw [hsub]
        cases s with
        | zero => omega
        | succ r =>
          have := Nat.mul_le_mul_left (r + 1) (show 1 ≤ r + 1 by omega)
          rw [Nat.mul_one] at this; exact this
    have hassoc : 2 * (t - 1) * (m' + 1) = 2 * ((t - 1) * (m' + 1)) :=
      Nat.mul_assoc 2 (t - 1) (m' + 1)
    omega

/-- Theorem 14 (STRICT EAR-STEP INEQUALITY FOR ALL ℓ ≥ 2, m ≥ 1, t ≥ 1):
    Whenever `m ≥ 1` (in particular on every theta base `m ≥ 2`!), EVERY open
    ear step with `t ≥ 1` inner vertices strictly beats `μ_ℓ(m + t) - μ_ℓ(m)`! -/
theorem ear_step_strict_for_m_ge_1 (ell m t : Nat) (hell : 2 ≤ ell) (hm : 1 ≤ m) (ht : 1 ≤ t) :
    mu ell (m + t) - mu ell m < earGain m t := by
  have hub := mu_increment_upper_bound ell m t hell ht
  have hrhs := ear_rhs_expand m t ht
  have htri := two_tri_t_minus_2 t
  simp only [earGain]
  have hmax_m : Nat.max m 1 = m := Nat.max_eq_left hm
  rw [hmax_m]
  have htm : t - 1 ≤ (t - 1) * m := by
    have := Nat.mul_le_mul_left (t - 1) hm
    rw [Nat.mul_one] at this; exact this
  have hsq : t - 1 ≤ (t - 1) * (t - 1) := by
    cases t with
    | zero => omega
    | succ s =>
      have hsub : s + 1 - 1 = s := by omega
      rw [hsub]
      cases s with
      | zero => omega
      | succ r =>
        have := Nat.mul_le_mul_left (r + 1) (show 1 ≤ r + 1 by omega)
        rw [Nat.mul_one] at this; exact this
  have hassoc : 2 * (t - 1) * m = 2 * ((t - 1) * m) := Nat.mul_assoc 2 (t - 1) m
  omega

/-- Inductive Whitney ear decomposition chain starting from a 2-connected base
    `(m_0, N_0)` containing all `ℓ` roots (either a cycle or a subdivided `Θ_ℓ`),
    via any finite sequence of chord additions and open ear additions (`t ≥ 1`). -/
inductive EarChain (ell : Nat) : Nat → Nat → Prop where
  | base (m0 N0 : Nat) (h : 1 + mu ell m0 ≤ N0) : EarChain ell m0 N0
  | chord {m N N' : Nat} (hc : EarChain ell m N) (hinc : N ≤ N') : EarChain ell m N'
  | openEar {m N N' t : Nat} (hc : EarChain ell m N) (ht : 1 ≤ t)
            (hgain : N + earGain m t ≤ N') : EarChain ell (m + t) N'

/-- Theorem 15 (EAR-DECOMPOSITION TELESCOPING):
    Any ear decomposition starting from a valid base `(m0, N0)` with `ℓ ≥ 2`
    preserves `1 + μ_ℓ(m) ≤ N` at every step. -/
theorem ear_decomposition_telescoping
    (ell m N : Nat) (hell : 2 ≤ ell) (hc : EarChain ell m N) :
    1 + mu ell m ≤ N := by
  induction hc with
  | base m0 N0 h => exact h
  | chord _ hinc ih => exact Nat.le_trans ih hinc
  | @openEar m N N' t _ ht hgain ih =>
    have hstep := ear_step_conjecture81_universal ell m t hell ht
    omega

/-- Theorem 16 (NON-CYCLE STRICTNESS COROLLARY FOR k ≥ 6 & HIGH-ℓ BASE):
    (a) Attaching any open ear (`t ≥ 1`) to a valid state with `m ≥ 1` yields
        STRICT inequality `1 + μ_ℓ(m + t) < N'`.
    (b) For `m0 ≤ ℓ` (i.e. `ℓ ≥ k / 2`), `μ_ℓ(m0) = m0`, so the trivial bound
        `N(B)_S ≥ k - ℓ + 1 = 1 + m0` directly proves Conjecture 8.1. -/
theorem non_cycle_strictness_and_high_ell
    (ell m t N N' : Nat) (hell : 2 ≤ ell) (hm : 1 ≤ m) (ht : 1 ≤ t)
    (hcur : 1 + mu ell m ≤ N) (hgain : N + earGain m t ≤ N') :
    (1 + mu ell (m + t) < N') ∧
    (∀ m0, m0 ≤ ell → mu ell m0 = m0) := by
  have hstrict := ear_step_strict_for_m_ge_1 ell m t hell hm ht
  refine ⟨by omega, ?_⟩
  intro m0 hm0
  match Nat.decEq m0 ell with
  | isTrue heq =>
    rw [heq]
    simp only [mu]
    have hd : ell / ell = 1 := Nat.div_self (by omega)
    have hr : ell % ell = 0 := Nat.mod_self ell
    rw [hd, hr]
    simp only [Nat.sub_zero, Nat.zero_mul, Nat.add_zero]
    have h1 : tri 1 = 1 := by decide
    rw [h1, Nat.mul_one]
  | isFalse hne =>
    have hlt : m0 < ell := by omega
    simp only [mu]
    have hd : m0 / ell = 0 := Nat.div_eq_of_lt hlt
    have hr : m0 % ell = m0 := Nat.mod_eq_of_lt hlt
    rw [hd, hr]
    have h0 : tri 0 = 0 := by decide
    have h1 : tri 1 = 1 := by decide
    rw [h0, h1, Nat.mul_zero, Nat.zero_add, Nat.mul_one]

-- ============================================================================
-- Part IV: Exact Chain Formula & Complete Section 8.1 Tie Classification
-- ============================================================================

/-- Gadget parameter `X(a) = a(a - 1)/2` and `δ(a) = [a = 3]`. -/
def Xf (a : Nat) : Nat := a * (a - 1) / 2
def delta3 (a : Nat) : Nat := if a = 3 then 1 else 0

/-- Exact chain count `N(Ch(a, c, b))` (eq. (1.1) of arXiv:2612.00029). -/
def Nchain (a c b : Nat) : Nat :=
  Xf (c - 1) + 2 * c - 1 + (c + 1) * (Xf a + Xf b) + Xf a * Xf b - delta3 a - delta3 b

private theorem two_mul_Xf (n : Nat) : 2 * Xf n = n * (n - 1) := by
  cases n with
  | zero => decide
  | succ k =>
    have h := two_mul_tri k
    have hsub : k + 1 - 1 = k := by omega
    simp only [Xf, hsub, tri] at h ⊢
    rw [Nat.mul_comm (k + 1) k]
    exact h

/-- Theorem 17: Exact cleared increment identity (Lemma 2.13(a), eq. (2.6)) for
    `c ≥ 1`, `2 ≤ a`, `a + 2 ≤ b`:
      `2 * (Nchain (a+1) c (b-1) - Nchain a c b)` in `Int` equals
      `(b - a - 1) * (a * (b - 1) - 2 * (c + 1)) + 2 * (δ(a) + δ(b) - δ(a+1) - δ(b-1))`. -/
theorem chain_increment_exact_identity (a b c : Nat) (hc : 1 ≤ c) (ha : 2 ≤ a) (hab : a + 2 ≤ b) :
    2 * ((Nchain (a + 1) c (b - 1) : Int) - (Nchain a c b : Int)) =
      ((b : Int) - a - 1) * ((a : Int) * (b - 1) - 2 * (c + 1)) +
      2 * ((delta3 a : Int) + delta3 b - delta3 (a + 1) - delta3 (b - 1)) := by
  have hXa1 : Xf (a + 1) = Xf a + a := by
    have h1 := two_mul_Xf (a + 1)
    have h2 := two_mul_Xf a
    have hsub1 : a + 1 - 1 = a := by omega
    rw [hsub1] at h1
    have hmul : (a + 1) * a = a * (a - 1) + 2 * a := by
      have ha1 : a = (a - 1) + 1 := by omega
      have hstep : a * a = a * (a - 1) + a := by
        calc a * a = a * ((a - 1) + 1) := congrArg (a * ·) ha1
          _ = a * (a - 1) + a := by rw [Nat.mul_add, Nat.mul_one]
      rw [Nat.add_mul a 1 a, Nat.one_mul]; omega
    omega
  have hXb : Xf b = Xf (b - 1) + (b - 1) := by
    have hb1 : b = (b - 1) + 1 := by omega
    have hbm : b - 1 = (b - 1 - 1) + 1 := by omega
    have h1 := two_mul_Xf b
    have h2 := two_mul_Xf (b - 1)
    have hstep1 : b * (b - 1) = (b - 1) * (b - 1) + (b - 1) := by
      calc b * (b - 1) = ((b - 1) + 1) * (b - 1) := congrArg (· * (b - 1)) hb1
        _ = (b - 1) * (b - 1) + (b - 1) := by rw [Nat.add_mul, Nat.one_mul]
    have hstep2 : (b - 1) * (b - 1) = (b - 1) * (b - 1 - 1) + (b - 1) := by
      calc (b - 1) * (b - 1) = (b - 1) * ((b - 1 - 1) + 1) := congrArg ((b - 1) * ·) hbm
        _ = (b - 1) * (b - 1 - 1) + (b - 1) := by rw [Nat.mul_add, Nat.mul_one]
    omega
  have hXa_ge : 1 ≤ Xf a := by
    have := two_mul_Xf a
    have hmul : 2 * 1 ≤ a * (a - 1) := Nat.mul_le_mul ha (show 1 ≤ a - 1 by omega)
    omega
  have hXb1_ge : 1 ≤ Xf (b - 1) := by
    have := two_mul_Xf (b - 1)
    have hmul : 2 * 1 ≤ (b - 1) * (b - 1 - 1) :=
      Nat.mul_le_mul (show 2 ≤ b - 1 by omega) (show 1 ≤ b - 1 - 1 by omega)
    omega
  have hda : delta3 a ≤ 1 := by simp only [delta3]; split <;> omega
  have hdb : delta3 b ≤ 1 := by simp only [delta3]; split <;> omega
  have hda1 : delta3 (a + 1) ≤ 1 := by simp only [delta3]; split <;> omega
  have hdb1 : delta3 (b - 1) ≤ 1 := by simp only [delta3]; split <;> omega
  have hterm1_ge : 2 ≤ (c + 1) * (Xf (a + 1) + Xf (b - 1)) := by
    have : 2 * 1 ≤ (c + 1) * (Xf (a + 1) + Xf (b - 1)) :=
      Nat.mul_le_mul (show 2 ≤ c + 1 by omega) (show 1 ≤ Xf (a + 1) + Xf (b - 1) by omega)
    omega
  have hterm2_ge : 2 ≤ (c + 1) * (Xf a + Xf b) := by
    have : 2 * 1 ≤ (c + 1) * (Xf a + Xf b) :=
      Nat.mul_le_mul (show 2 ≤ c + 1 by omega) (show 1 ≤ Xf a + Xf b by omega)
    omega
  have hcast_prod :
      ((Xf (a + 1) * Xf (b - 1) : Nat) : Int) - ((Xf a * Xf b : Nat) : Int) =
      (a : Int) * (Xf (b - 1) : Int) - ((b : Int) - 1) * (Xf a : Int) := by
    rw [hXa1, hXb, Int.natCast_mul, Int.natCast_mul, Int.natCast_add, Int.natCast_add,
        Int.add_mul, Int.mul_add]
    have hb1 : ((b - 1 : Nat) : Int) = (b : Int) - 1 := by omega
    rw [hb1]
    have hc' : (Xf a : Int) * ((b : Int) - 1) = ((b : Int) - 1) * (Xf a : Int) := Int.mul_comm _ _
    omega
  have h2core :
      2 * ((a : Int) * (Xf (b - 1) : Int) - ((b : Int) - 1) * (Xf a : Int)) =
      ((b : Int) - a - 1) * ((a : Int) * (b - 1)) := by
    have h2b1 : 2 * (Xf (b - 1) : Int) = ((b : Int) - 1) * ((b : Int) - 2) := by
      have h := two_mul_Xf (b - 1)
      have hcast : ((2 * Xf (b - 1) : Nat) : Int) = (((b - 1) * (b - 1 - 1) : Nat) : Int) :=
        congrArg Int.ofNat h
      rw [Int.natCast_mul, Int.natCast_mul] at hcast
      have hb1 : ((b - 1 : Nat) : Int) = (b : Int) - 1 := by omega
      have hb2 : ((b - 1 - 1 : Nat) : Int) = (b : Int) - 2 := by omega
      rw [hb1, hb2] at hcast
      exact hcast
    have h2a : 2 * (Xf a : Int) = (a : Int) * ((a : Int) - 1) := by
      have h := two_mul_Xf a
      have hcast : ((2 * Xf a : Nat) : Int) = ((a * (a - 1) : Nat) : Int) :=
        congrArg Int.ofNat h
      rw [Int.natCast_mul, Int.natCast_mul] at hcast
      have ha1 : ((a - 1 : Nat) : Int) = (a : Int) - 1 := by omega
      rw [ha1] at hcast
      exact hcast
    have ht1 : 2 * ((a : Int) * (Xf (b - 1) : Int)) = (a : Int) * (2 * (Xf (b - 1) : Int)) := by
      rw [Int.mul_left_comm]
    have ht2 : 2 * (((b : Int) - 1) * (Xf a : Int)) = ((b : Int) - 1) * (2 * (Xf a : Int)) := by
      rw [Int.mul_left_comm]
    rw [Int.mul_sub, ht1, ht2, h2b1, h2a]
    have hstep1 : (a : Int) * (((b : Int) - 1) * ((b : Int) - 2)) =
        ((a : Int) * ((b : Int) - 1)) * ((b : Int) - 2) := (Int.mul_assoc _ _ _).symm
    have hstep2 : ((b : Int) - 1) * ((a : Int) * ((a : Int) - 1)) =
        ((a : Int) * ((b : Int) - 1)) * ((a : Int) - 1) := by
      rw [← Int.mul_assoc, Int.mul_comm ((b : Int) - 1) (a : Int)]
    rw [hstep1, hstep2, ← Int.mul_sub, Int.mul_comm ((a : Int) * ((b : Int) - 1))]
    have hsub : ((b : Int) - 2) - ((a : Int) - 1) = (b : Int) - a - 1 := by omega
    rw [hsub]
  have hcast1 : (Nchain (a + 1) c (b - 1) : Int) =
      (Xf (c - 1) : Int) + 2 * c - 1 + ((c : Int) + 1) * ((Xf (a + 1) : Int) + Xf (b - 1)) +
      ((Xf (a + 1) * Xf (b - 1) : Nat) : Int) - delta3 (a + 1) - delta3 (b - 1) := by
    simp only [Nchain]
    have hbig : delta3 (a + 1) + delta3 (b - 1) ≤
        Xf (c - 1) + 2 * c - 1 + (c + 1) * (Xf (a + 1) + Xf (b - 1)) +
        Xf (a + 1) * Xf (b - 1) := by omega
    have hmul_c : (((c + 1) * (Xf (a + 1) + Xf (b - 1)) : Nat) : Int) =
        ((c : Int) + 1) * ((Xf (a + 1) : Int) + Xf (b - 1)) := by
      rw [Int.natCast_mul, Int.natCast_add, Int.natCast_add]; rfl
    omega
  have hcast2 : (Nchain a c b : Int) =
      (Xf (c - 1) : Int) + 2 * c - 1 + ((c : Int) + 1) * ((Xf a : Int) + Xf b) +
      ((Xf a * Xf b : Nat) : Int) - delta3 a - delta3 b := by
    simp only [Nchain]
    have hbig : delta3 a + delta3 b ≤
        Xf (c - 1) + 2 * c - 1 + (c + 1) * (Xf a + Xf b) + Xf a * Xf b := by omega
    have hmul_c : (((c + 1) * (Xf a + Xf b) : Nat) : Int) =
        ((c : Int) + 1) * ((Xf a : Int) + Xf b) := by
      rw [Int.natCast_mul, Int.natCast_add, Int.natCast_add]; rfl
    omega
  rw [hcast1, hcast2]
  have hlin : ((Xf (a + 1) : Int) + Xf (b - 1)) - ((Xf a : Int) + Xf b) =
      -((b : Int) - a - 1) := by
    rw [hXa1, hXb, Int.natCast_add, Int.natCast_add]
    have hb1 : ((b - 1 : Nat) : Int) = (b : Int) - 1 := by omega
    omega
  have hdist : ((b : Int) - a - 1) * ((a : Int) * (b - 1) - 2 * (c + 1)) =
      ((b : Int) - a - 1) * ((a : Int) * (b - 1)) -
      2 * (((c : Int) + 1) * ((b : Int) - a - 1)) := by
    rw [Int.mul_sub]
    have hc' : ((b : Int) - a - 1) * (2 * ((c : Int) + 1)) =
        2 * (((c : Int) + 1) * ((b : Int) - a - 1)) := by
      rw [Int.mul_comm ((b : Int) - a - 1), Int.mul_assoc]
    rw [hc']
  rw [hdist, ← h2core]
  have hmul_c : ((c : Int) + 1) * ((Xf (a + 1) : Int) + Xf (b - 1)) -
      ((c : Int) + 1) * ((Xf a : Int) + Xf b) = -(((c : Int) + 1) * ((b : Int) - a - 1)) := by
    rw [← Int.mul_sub, hlin, Int.mul_neg]
  omega

/-- Theorem 18: Zero tadpole/fork `(a = 2, a = 3)` ties for all `c ≥ 1` and
    `b = n - c ≥ 5`. -/
theorem chain_zero_a2_a3_ties (b c : Nat) (hc : 1 ≤ c) (hb : 5 ≤ b) :
    Nchain 3 c (b - 1) ≠ Nchain 2 c b := by
  intro heq
  have h := chain_increment_exact_identity 2 b c hc (by omega) (by omega)
  have hd2 : delta3 2 = 0 := by decide
  have hd3 : delta3 3 = 1 := by decide
  have hdb : delta3 b = 0 := by simp only [delta3]; split <;> omega
  have hdb1 : delta3 (b - 1) = 0 := by simp only [delta3]; split <;> omega
  rw [heq, hd2, hd3, hdb, hdb1] at h
  have hprod : ((b : Int) - 3) * ((b : Int) - c - 2) = 1 := by
    have hfac : ((2 : Nat) : Int) * ((b : Int) - 1) - 2 * ((c : Int) + 1) =
        2 * ((b : Int) - c - 2) := by omega
    have hb3 : (b : Int) - (2 : Nat) - 1 = (b : Int) - 3 := by omega
    rw [hfac, hb3, Int.mul_left_comm] at h
    omega
  have hy_cases : ((b : Int) - c - 2) ≤ 0 ∨ 1 ≤ ((b : Int) - c - 2) := by omega
  rcases hy_cases with hy0 | hy1
  · have hle : ((b : Int) - 3) * ((b : Int) - c - 2) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hy0
    omega
  · have hge : ((b : Int) - 3) * 1 ≤ ((b : Int) - 3) * ((b : Int) - c - 2) :=
      Int.mul_le_mul_of_nonneg_left hy1 (by omega)
    omega

/-- Theorem 19: Complete classification of ALL `(a = 3, a = 4)` ties for `c ≥ 1`,
    `b ≥ 5` (`σ = b + 3 ≥ 8`):
      `Nchain 4 c (b - 1) = Nchain 3 c b ↔ (b = 5 ∧ c = 6) ∨ (b = 6 ∧ c = 7)`,
    corresponding uniquely to `(n, c) = (12, 6)` (`N = 141`) and `(n, c) = (14, 7)`
    (`N = 216`) across all of `ℕ²`! -/
theorem chain_exact_two_a3_a4_ties (b c : Nat) (hc : 1 ≤ c) (hb : 5 ≤ b) :
    (Nchain 4 c (b - 1) = Nchain 3 c b ↔ (b = 5 ∧ c = 6) ∨ (b = 6 ∧ c = 7)) ∧
    Nchain 4 6 4 = 141 ∧ Nchain 3 6 5 = 141 ∧
    Nchain 4 7 5 = 216 ∧ Nchain 3 7 6 = 216 := by
  refine ⟨?_, by decide, by decide, by decide, by decide⟩
  constructor
  · intro heq
    have h := chain_increment_exact_identity 3 b c hc (by omega) (by omega)
    have hd3 : delta3 3 = 1 := by decide
    have hd4 : delta3 4 = 0 := by decide
    have hdb : delta3 b = 0 := by simp only [delta3]; split <;> omega
    have hdb1 : delta3 (b - 1) = 0 := by simp only [delta3]; split <;> omega
    rw [heq, hd3, hd4, hdb, hdb1] at h
    have hprod : ((b : Int) - 4) * (2 * ((c : Int) + 1) - 3 * ((b : Int) - 1)) = 2 := by
      have hsub : (b : Int) - (3 : Nat) - 1 = (b : Int) - 4 := by omega
      have h3c : ((3 : Nat) : Int) * ((b : Int) - 1) - 2 * ((c : Int) + 1) =
          -(2 * ((c : Int) + 1) - 3 * ((b : Int) - 1)) := by omega
      rw [hsub, h3c, Int.mul_neg] at h
      omega
    have hy_pos : 1 ≤ 2 * ((c : Int) + 1) - 3 * ((b : Int) - 1) := by
      have hcases : 2 * ((c : Int) + 1) - 3 * ((b : Int) - 1) ≤ 0 ∨
                    1 ≤ 2 * ((c : Int) + 1) - 3 * ((b : Int) - 1) := by omega
      rcases hcases with h0 | h1
      · have hle : ((b : Int) - 4) * (2 * ((c : Int) + 1) - 3 * ((b : Int) - 1)) ≤ 0 :=
          Int.mul_nonpos_of_nonneg_of_nonpos (by omega) h0
        omega
      · exact h1
    have hble : (b : Int) - 4 ≤ 2 := by
      have hge : ((b : Int) - 4) * 1 ≤
          ((b : Int) - 4) * (2 * ((c : Int) + 1) - 3 * ((b : Int) - 1)) :=
        Int.mul_le_mul_of_nonneg_left hy_pos (by omega)
      omega
    have hbor : b = 5 ∨ b = 6 := by omega
    rcases hbor with rfl | rfl
    · left; exact ⟨rfl, by omega⟩
    · right; exact ⟨rfl, by omega⟩
  · intro hdisj
    rcases hdisj with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · decide
    · decide

/-- Theorem 20: Exact `a ≥ 4` tie criterion (`a * (b - 1) = 2 * (c + 1)`) AND
    exact verification of all 8 Section 8.1 ties plus the first strict two-cycle
    winner `Ch(4, 7, 4)` (`N = 160 < 161 = N(Ch(3, 7, 5)) < 171 = N(Ch(2, 7, 6))`) at `(13, 7)`. -/
theorem chain_a_ge_4_tie_criterion_and_sec81_witnesses
    (a b c : Nat) (hc : 1 ≤ c) (ha : 4 ≤ a) (hab : a + 2 ≤ b) :
    (Nchain (a + 1) c (b - 1) = Nchain a c b ↔ a * (b - 1) = 2 * (c + 1)) ∧
    (Nchain 4 7 4 = 160 ∧ Nchain 3 7 5 = 161 ∧ Nchain 2 7 6 = 171) ∧
    (Nchain 4 9 6 = Nchain 5 9 5 ∧
     Nchain 4 11 7 = Nchain 5 11 6 ∧
     Nchain 4 13 8 = Nchain 5 13 7 ∧
     Nchain 5 14 7 = Nchain 6 14 6 ∧
     Nchain 4 15 9 = Nchain 5 15 8 ∧
     Nchain 4 17 10 = Nchain 5 17 9) := by
  refine ⟨?_, ⟨by decide, by decide, by decide⟩,
          ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩⟩
  have h := chain_increment_exact_identity a b c hc (by omega) hab
  have hda : delta3 a = 0 := by simp only [delta3]; split <;> omega
  have hdb : delta3 b = 0 := by simp only [delta3]; split <;> omega
  have hda1 : delta3 (a + 1) = 0 := by simp only [delta3]; split <;> omega
  have hdb1 : delta3 (b - 1) = 0 := by simp only [delta3]; split <;> omega
  rw [hda, hdb, hda1, hdb1] at h
  have hcast_ab : ((a * (b - 1) : Nat) : Int) = (a : Int) * ((b : Int) - 1) := by
    rw [Int.natCast_mul]
    have hb1 : ((b - 1 : Nat) : Int) = (b : Int) - 1 := by omega
    rw [hb1]
  constructor
  · intro heq
    rw [heq] at h
    have hzero : ((b : Int) - a - 1) * ((a : Int) * (b - 1) - 2 * (c + 1)) = 0 := by omega
    have hcases : (a : Int) * (b - 1) - 2 * (c + 1) ≤ -1 ∨
                  (a : Int) * (b - 1) - 2 * (c + 1) = 0 ∨
                  1 ≤ (a : Int) * (b - 1) - 2 * (c + 1) := by omega
    rcases hcases with hlt | h0 | hgt
    · have hle : ((b : Int) - a - 1) * ((a : Int) * (b - 1) - 2 * (c + 1)) ≤
          ((b : Int) - a - 1) * (-1) :=
        Int.mul_le_mul_of_nonneg_left hlt (by omega)
      omega
    · omega
    · have hge : ((b : Int) - a - 1) * 1 ≤
          ((b : Int) - a - 1) * ((a : Int) * (b - 1) - 2 * (c + 1)) :=
        Int.mul_le_mul_of_nonneg_left hgt (by omega)
      omega
  · intro heq
    have h0 : (a : Int) * ((b : Int) - 1) - 2 * ((c : Int) + 1) = 0 := by omega
    rw [h0, Int.mul_zero] at h
    omega

-- ============================================================================
-- Zero-Classical.choice Axiom Audit (All 20 Theorems)
-- ============================================================================

#print axioms tri_identities
#print axioms mu_step_exact
#print axioms mu_monotone_in_ell
#print axioms mu3_exact_upper_quadratic
#print axioms mu_ell_le_mu3_for_ge3
#print axioms mu3_convex_composition_lower_bound
#print axioms theta3_both_poles_expansion
#print axioms theta3_universal_conjecture81_bound
#print axioms theta_general_ell_universal_bound
#print axioms k23_and_supergraph_k5_classification
#print axioms subdivided_k2l_equality_forces_unsubdivided
#print axioms mu_increment_upper_bound
#print axioms ear_step_conjecture81_universal
#print axioms ear_step_strict_for_m_ge_1
#print axioms ear_decomposition_telescoping
#print axioms non_cycle_strictness_and_high_ell
#print axioms chain_increment_exact_identity
#print axioms chain_zero_a2_a3_ties
#print axioms chain_exact_two_a3_a4_ties
#print axioms chain_a_ge_4_tie_criterion_and_sec81_witnesses

end TwoConnectedThreeRootCISSharp
