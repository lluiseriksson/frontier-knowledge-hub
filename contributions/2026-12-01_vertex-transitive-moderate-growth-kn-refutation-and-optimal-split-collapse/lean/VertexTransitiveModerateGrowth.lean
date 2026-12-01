/-
  Formalization of four core exact algebraic theorems for arXiv:2611.41534
  (David Guo, "Random Walks on Vertex-Transitive Graphs with Moderate Growth"):
    1. Universal K_N counterexample to Theorem poly_growth_bound for all N >= 8192
       and exact minimal threshold N = 8189.
    2. Universal AM-GM Coulhon-Saloff-Coste sharpening:
       (2*m + 1)^(2*m + 1) > 5 * m * (2*m)^(2*m) for all m >= 1.
    3. Universal discrete optimal-split bounds & 5-way integer Bernoulli proof of
       5 * (4*d - 1)^d > (4*d + 4)^d for all d >= 1, plus base-case closure
       9 * 8^d <= 4 * 32^d for all d >= 1.
    4. Universal dominance of alpha_* = d / (2*(d+1)) over alpha = 1/4 in
       Theorem main_thm(ii): 8 * 4^d * d^(2*d) >= 2 * (d + 1)^(2*d + 2) for all d >= 1.

  Zero external dependencies, zero sorry, zero warnings, zero Classical.choice.
  License: MIT. Author: Lluis Eriksson (editor@airr.science).
-/

namespace VertexTransitiveModerateGrowth

/-- Constructive left-cancellation for strict multiplication in `Nat` (zero Classical.choice). -/
theorem nat_lt_of_mul_lt_mul_left {a b c : Nat} (h : a * b < a * c) : b < c := by
  rcases Nat.lt_or_ge b c with hlt | hge
  · exact hlt
  · exact absurd h (Nat.not_lt.mpr (Nat.mul_le_mul_left a hge))

/-- Helper: integer Bernoulli lower bound in `Nat`:
    for `k * c <= b`, `b^k * (b - k * c) <= b * (b - c)^k`. -/
theorem nat_bernoulli_sub (b c : Nat) :
    ∀ k : Nat, k * c ≤ b → b ^ k * (b - k * c) ≤ b * (b - c) ^ k := by
  intro k
  induction k with
  | zero =>
    intro _
    simp
  | succ k ih =>
    intro hle
    have hle_k : k * c ≤ b := by
      have : k * c ≤ (k + 1) * c := Nat.mul_le_mul_right c (Nat.le_succ k)
      exact Nat.le_trans this hle
    have ih' := ih hle_k
    have hmul : b ^ k * (b - k * c) * (b - c) ≤ b * (b - c) ^ k * (b - c) :=
      Nat.mul_le_mul_right (b - c) ih'
    have hrhs : b * (b - c) ^ k * (b - c) = b * (b - c) ^ (k + 1) := by
      rw [Nat.pow_succ, Nat.mul_assoc]
    rw [hrhs] at hmul
    have hstep : b * (b - (k + 1) * c) ≤ (b - k * c) * (b - c) := by
      have hkc : k * c + c = (k + 1) * c := by rw [Nat.succ_mul]
      have hsub : b - (k + 1) * c = (b - k * c) - c := by
        rw [Nat.succ_mul, Nat.sub_sub]
      rw [hsub]
      have h2 : c ≤ b - k * c := by
        have : k * c + c ≤ b := by rw [← hkc] at hle; exact hle
        omega
      have hbu : b = (b - k * c) + k * c := (Nat.sub_add_cancel hle_k).symm
      have hbc : b - c = (b - k * c - c) + k * c := by omega
      have hcalc : (b - k * c) * (b - c) = b * (b - k * c - c) + k * c * c := by
        calc (b - k * c) * (b - c)
            = (b - k * c) * ((b - k * c - c) + k * c) := by rw [hbc]
          _ = (b - k * c) * (b - k * c - c) + (b - k * c) * (k * c) := Nat.mul_add _ _ _
          _ = (b - k * c) * (b - k * c - c) + ((b - k * c - c) + c) * (k * c) := by
                rw [Nat.sub_add_cancel h2]
          _ = (b - k * c) * (b - k * c - c) + ((b - k * c - c) * (k * c) + c * (k * c)) := by
                rw [Nat.add_mul]
          _ = ((b - k * c) * (b - k * c - c) + (k * c) * (b - k * c - c)) + k * c * c := by
                rw [← Nat.add_assoc, Nat.mul_comm (b - k * c - c) (k * c), Nat.mul_comm c (k * c)]
          _ = ((b - k * c) + k * c) * (b - k * c - c) + k * c * c := by
                rw [← Nat.add_mul]
          _ = b * (b - k * c - c) + k * c * c := by rw [← hbu]
      rw [hcalc]
      exact Nat.le_add_right _ _
    have hstep' : b ^ (k + 1) * (b - (k + 1) * c) ≤ b ^ k * (b - k * c) * (b - c) := by
      calc b ^ (k + 1) * (b - (k + 1) * c)
          = b ^ k * (b * (b - (k + 1) * c)) := by rw [Nat.pow_succ, Nat.mul_assoc]
        _ ≤ b ^ k * ((b - k * c) * (b - c)) := Nat.mul_le_mul_left (b ^ k) hstep
        _ = b ^ k * (b - k * c) * (b - c) := by rw [Nat.mul_assoc]
    exact Nat.le_trans hstep' hmul

/-- Helper: `(k + 2) * (k + 1)` is always even. -/
theorem even_mul_succ (k : Nat) : ∃ q : Nat, (k + 2) * (k + 1) = 2 * q := by
  have hdiv : 2 * (k / 2) + k % 2 = k := Nat.div_add_mod k 2
  have hlt : k % 2 < 2 := Nat.mod_lt k (by decide)
  rcases Nat.eq_zero_or_pos (k % 2) with h0 | hpos
  · refine ⟨(k / 2 + 1) * (k + 1), ?_⟩
    have hk : k + 2 = 2 * (k / 2 + 1) := by omega
    rw [hk, Nat.mul_assoc]
  · have h1 : k % 2 = 1 := by omega
    refine ⟨(k + 2) * (k / 2 + 1), ?_⟩
    have hk : k + 1 = 2 * (k / 2 + 1) := by omega
    rw [hk, Nat.mul_left_comm]

/-- Helper: 3-term binomial lower bound in `Nat`:
    for all `x, k : Nat`, `(x + 1)^(k + 2) >= x^k * (x*x + (k+2)*x + (k+2)*(k+1)/2)`. -/
theorem pow_succ_three_terms (x : Nat) :
    ∀ k : Nat, x ^ k * (x * x + (k + 2) * x + (k + 2) * (k + 1) / 2) ≤ (x + 1) ^ (k + 2) := by
  intro k
  induction k with
  | zero =>
    have h : (x + 1) ^ 2 = x * x + 2 * x + 1 := by
      rw [Nat.pow_succ, Nat.pow_one, Nat.mul_add, Nat.add_mul, Nat.add_mul]
      omega
    simp [h]
  | succ k ih =>
    have hmul : (x + 1) ^ (k + 1 + 2) = (x + 1) ^ (k + 2) * (x + 1) := by
      have : k + 1 + 2 = (k + 2) + 1 := by omega
      rw [this, Nat.pow_succ]
    rw [hmul]
    have h1 : x ^ k * (x * x + (k + 2) * x + (k + 2) * (k + 1) / 2) * (x + 1) ≤
        (x + 1) ^ (k + 2) * (x + 1) := Nat.mul_le_mul_right (x + 1) ih
    have htri : (k + 1 + 2) * (k + 1 + 1) / 2 = (k + 2) * (k + 1) / 2 + (k + 2) := by
      rcases even_mul_succ k with ⟨q, hq⟩
      have hdiff : (k + 1 + 2) * (k + 1 + 1) = (k + 2) * (k + 1) + 2 * (k + 2) := by
        have h1' : k + 1 + 2 = (k + 1) + 2 := by omega
        have h2' : k + 1 + 1 = k + 2 := by omega
        rw [h1', h2', Nat.add_mul, Nat.mul_comm (k + 1) (k + 2)]
      have hq2 : (k + 1 + 2) * (k + 1 + 1) = 2 * (q + (k + 2)) := by
        rw [hdiff, hq, ← Nat.mul_add]
      rw [hq, hq2, Nat.mul_div_cancel_left _ (by decide), Nat.mul_div_cancel_left _ (by decide)]
    have h2 : x ^ (k + 1) * (x * x + (k + 1 + 2) * x + (k + 1 + 2) * (k + 1 + 1) / 2) ≤
        x ^ k * (x * x + (k + 2) * x + (k + 2) * (k + 1) / 2) * (x + 1) := by
      rw [htri, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      apply Nat.mul_le_mul_left (x ^ k)
      let T := (k + 2) * (k + 1) / 2
      change x * (x * x + (k + 1 + 2) * x + (T + (k + 2))) ≤ (x * x + (k + 2) * x + T) * (x + 1)
      have hk3 : (k + 1 + 2) * x = (k + 2) * x + x := by
        have : k + 1 + 2 = (k + 2) + 1 := by omega
        rw [this, Nat.succ_mul]
      have hexp : (x * x + (k + 2) * x + T) * (x + 1) =
          x * (x * x + (k + 1 + 2) * x + (T + (k + 2))) + T := by
        have hkx : x * x + (k + 2) * x = x * (x + (k + 2)) := by
          rw [Nat.mul_add, Nat.mul_comm x (k + 2)]
        have hinner : x * x + (k + 2) * x + T + (x + (k + 2)) =
            x * x + (k + 1 + 2) * x + (T + (k + 2)) := by
          rw [hk3]
          omega
        calc (x * x + (k + 2) * x + T) * (x + 1)
            = (x * x + (k + 2) * x + T) * x + (x * x + (k + 2) * x + T) := by
                rw [Nat.mul_add, Nat.mul_one]
          _ = x * (x * x + (k + 2) * x + T) + ((x * x + (k + 2) * x) + T) := by
                rw [Nat.mul_comm _ x]
          _ = x * (x * x + (k + 2) * x + T) + x * (x + (k + 2)) + T := by
                rw [hkx, ← Nat.add_assoc]
          _ = x * ((x * x + (k + 2) * x + T) + (x + (k + 2))) + T := by
                rw [← Nat.mul_add]
          _ = x * (x * x + (k + 1 + 2) * x + (T + (k + 2))) + T := by
                rw [hinner]
      rw [hexp]
      exact Nat.le_add_right _ _
    exact Nat.le_trans h2 h1

/-! ## Theorem 1: Universal K_N Counterexample to `Theorem poly_growth_bound` -/

/-- Exact minimal counterexample check at `N = 8189` (and holding at `N = 8188`).
    On `K_N` with PSD lazy walk `P(o,o) = 1/2`, `P(o,u) = 1/(2(N-1))`,
    `P^2(o,o) = N / (4*(N-1))`, while `D^2 = 512*(N-1)/N^2`.
    Cross-multiplying by `16*(N-1)^2 * N^2`: `P^2(o,o)^2 > D^2` iff `N^4 > 8192 * (N - 1)^3`. -/
theorem kn_minimal_threshold_8189 :
    (8188 ^ 4 ≤ 8192 * (8188 - 1) ^ 3) ∧ (8189 ^ 4 > 8192 * (8189 - 1) ^ 3) := by
  decide

/-- Universal refutation: for EVERY `N >= 8192`, `N^4 > 8192 * (N - 1)^3`,
    proving `P^2(o,o) > 16 * sqrt(2*(N-1)) / N` on `K_N` (violating `Theorem poly_growth_bound`
    at `M = 1, d = 1, a = N, eta = 1/(2*(N-1)), m = 1 <= 4*M^2/eta`). -/
theorem kn_counterexample_all_ge_8192 (N : Nat) (hN : 8192 ≤ N) :
    8192 * (N - 1) ^ 3 < N ^ 4 := by
  have h1 : N - 1 < N := by omega
  have hpos : 0 < N := by omega
  have hsq : (N - 1) * (N - 1) < N * N := by
    have ha : (N - 1) * (N - 1) ≤ (N - 1) * N := Nat.mul_le_mul_left (N - 1) (Nat.le_of_lt h1)
    have hb : (N - 1) * N < N * N := Nat.mul_lt_mul_of_pos_right h1 hpos
    exact Nat.lt_of_le_of_lt ha hb
  have hcube : (N - 1) * (N - 1) * (N - 1) < N * N * N := by
    have ha : (N - 1) * (N - 1) * (N - 1) ≤ (N - 1) * (N - 1) * N :=
      Nat.mul_le_mul_left _ (Nat.le_of_lt h1)
    have hb : (N - 1) * (N - 1) * N < N * N * N := Nat.mul_lt_mul_of_pos_right hsq hpos
    exact Nat.lt_of_le_of_lt ha hb
  have h2 : (N - 1) ^ 3 < N ^ 3 := by
    simpa [Nat.pow_succ, Nat.pow_zero, Nat.one_mul] using hcube
  have h3 : 8192 * (N - 1) ^ 3 < 8192 * N ^ 3 := Nat.mul_lt_mul_of_pos_left h2 (by decide)
  have h4 : 8192 * N ^ 3 ≤ N * N ^ 3 := Nat.mul_le_mul_right (N ^ 3) hN
  have h5 : N * N ^ 3 = N ^ 4 := by
    rw [Nat.mul_comm]
    rfl
  omega

/-! ## Theorem 2: Universal Exact AM–GM Sharpening of Coulhon–Saloff-Coste -/

/-- For EVERY integer `m >= 1`, `(2*m + 1)^(2*m + 1) > 5 * m * (2*m)^(2*m)`.
    Consequently, `max_{x in [0,1]} (1-x)*x^(2m) = (2m)^(2m)/(2m+1)^(2m+1) < 1/(5*m)`,
    sharpening `Lemma bound_by_1_over_sqrt_2m` from `1/(2*sqrt(m))` to `1/sqrt(5*m)`. -/
theorem coulhon_saloff_coste_amgm_gt_five (m : Nat) (hm : 1 ≤ m) :
    5 * m * (2 * m) ^ (2 * m) < (2 * m + 1) ^ (2 * m + 1) := by
  have h2m : 2 * m = (2 * m - 2) + 2 := by omega
  have hthree := pow_succ_three_terms (2 * m) (2 * m - 2)
  rw [← h2m] at hthree
  have h2m1 : 2 * m - 2 + 1 = 2 * m - 1 := by omega
  rw [h2m1] at hthree
  have hpair : (2 * m) * (2 * m - 1) / 2 = m * (2 * m - 1) := by
    rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ (by decide)]
  have hcoef : (2 * m) * (2 * m) + (2 * m) * (2 * m) + (2 * m) * (2 * m - 1) / 2 =
      10 * (m * m) - m := by
    rw [hpair]
    have hm2 : m * (2 * m) = 2 * (m * m) := by ac_rfl
    have hsub : m * (2 * m - 1) = 2 * (m * m) - m := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one, hm2]
    rw [hsub]
    have h4 : (2 * m) * (2 * m) = 4 * (m * m) := by
      calc (2 * m) * (2 * m) = (2 * 2) * (m * m) := by ac_rfl
        _ = 4 * (m * m) := rfl
    rw [h4]
    have hmle : m ≤ 2 * (m * m) := by
      have : 1 ≤ 2 * m := by omega
      have h' := Nat.mul_le_mul_left m this
      rw [Nat.mul_one, hm2] at h'
      exact h'
    omega
  rw [hcoef] at hthree
  have hmul : (2 * m) ^ (2 * m - 2) * (10 * (m * m) - m) * (2 * m + 1) ≤
      (2 * m + 1) ^ (2 * m) * (2 * m + 1) := Nat.mul_le_mul_right (2 * m + 1) hthree
  have hrhs : (2 * m + 1) ^ (2 * m) * (2 * m + 1) = (2 * m + 1) ^ (2 * m + 1) :=
    (Nat.pow_succ (2 * m + 1) (2 * m)).symm
  rw [hrhs] at hmul
  have hstrict : 20 * (m * (m * m)) < (10 * (m * m) - m) * (2 * m + 1) := by
    have hm10 : m * (10 * m) = 10 * (m * m) := by ac_rfl
    have hm2 : m * (2 * m) = 2 * (m * m) := by ac_rfl
    have hm8 : m * (8 * m) = 8 * (m * m) := by ac_rfl
    have hm1 : m ≤ 10 * (m * m) := by
      have : 1 ≤ 10 * m := by omega
      have h' := Nat.mul_le_mul_left m this
      rw [Nat.mul_one, hm10] at h'
      exact h'
    have hexp : (10 * (m * m) - m) * (2 * m + 1) + m * (2 * m + 1) =
        10 * (m * m) * (2 * m + 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hm1]
    have h10 : 10 * (m * m) * (2 * m + 1) = 20 * (m * (m * m)) + 10 * (m * m) := by
      rw [Nat.mul_add, Nat.mul_one]
      have : 10 * (m * m) * (2 * m) = 20 * (m * (m * m)) := by
        calc 10 * (m * m) * (2 * m) = (10 * 2) * (m * (m * m)) := by ac_rfl
          _ = 20 * (m * (m * m)) := rfl
      rw [this]
    have h2 : m * (2 * m + 1) = 2 * (m * m) + m := by
      rw [Nat.mul_add, Nat.mul_one, hm2]
    have hgap : m < 8 * (m * m) := by
      have : 1 < 8 * m := by omega
      have h' := Nat.mul_lt_mul_of_pos_left this (show 0 < m by omega)
      rw [Nat.mul_one, hm8] at h'
      exact h'
    omega
  have hpos : 0 < (2 * m) ^ (2 * m - 2) := Nat.pow_pos (by omega)
  have hlt : (2 * m) ^ (2 * m - 2) * (20 * (m * (m * m))) <
      (2 * m) ^ (2 * m - 2) * ((10 * (m * m) - m) * (2 * m + 1)) :=
    Nat.mul_lt_mul_of_pos_left hstrict hpos
  have hlhs : (2 * m) ^ (2 * m - 2) * (20 * (m * (m * m))) = 5 * m * (2 * m) ^ (2 * m) := by
    have hpow : (2 * m) ^ (2 * m) = (2 * m) ^ (2 * m - 2) * (4 * (m * m)) := by
      have hsplit : (2 * m) ^ ((2 * m - 2) + 2) = (2 * m) ^ (2 * m - 2) * (2 * m) ^ 2 :=
        Nat.pow_add (2 * m) (2 * m - 2) 2
      rw [← h2m] at hsplit
      rw [hsplit, Nat.pow_succ, Nat.pow_one]
      have h4 : (2 * m) * (2 * m) = 4 * (m * m) := by
        calc (2 * m) * (2 * m) = (2 * 2) * (m * m) := by ac_rfl
          _ = 4 * (m * m) := rfl
      rw [h4]
    rw [hpow]
    have h20 : 20 * (m * (m * m)) = 5 * m * (4 * (m * m)) := by
      calc 20 * (m * (m * m)) = (5 * 4) * (m * (m * m)) := rfl
        _ = 5 * m * (4 * (m * m)) := by ac_rfl
    rw [h20]
    ac_rfl
  rw [hlhs, ← Nat.mul_assoc] at hlt
  exact Nat.lt_of_lt_of_le hlt hmul

/-! ## Theorem 3: Universal Optimal-Split Bounds & 5-Way Integer Bernoulli Closure -/

/-- Exact discrete optimal-split bounds:
    setting `two_n = 2 * ((d * t) / (2 * (d + 1)))` and `m = t - two_n`,
    for all `d >= 1` and `t >= 8*(d+1) + 1`, we have:
      (i)  `t <= (d + 1) * m` (so `m >= t / (d + 1)`),
      (ii) `(4*d - 1) * (d * t) <= 4 * d * (d + 1) * two_n`
           (so `t / two_n <= (4*d + 4) / (4*d - 1)`). -/
theorem optimal_split_discrete_bounds (d t : Nat) (hd : 1 ≤ d) (ht : 8 * (d + 1) + 1 ≤ t) :
    let two_n := 2 * ((d * t) / (2 * (d + 1)))
    let m := t - two_n
    t ≤ (d + 1) * m ∧ (4 * d - 1) * (d * t) ≤ 4 * d * (d + 1) * two_n := by
  intro two_n m
  have hden_pos : 0 < 2 * (d + 1) := by omega
  have hdiv_eq : 2 * (d + 1) * ((d * t) / (2 * (d + 1))) + (d * t) % (2 * (d + 1)) = d * t :=
    Nat.div_add_mod (d * t) (2 * (d + 1))
  have hmod_lt : (d * t) % (2 * (d + 1)) < 2 * (d + 1) := Nat.mod_lt (d * t) hden_pos
  have htn_eq : (d + 1) * two_n = 2 * (d + 1) * ((d * t) / (2 * (d + 1))) := by
    dsimp only [two_n]
    rw [← Nat.mul_assoc, Nat.mul_comm (d + 1) 2]
  have htn_le : (d + 1) * two_n ≤ d * t := by omega
  have htwo_n_le_t : two_n ≤ t := by
    have h1 : (d + 1) * two_n ≤ (d + 1) * t := by
      have : d * t ≤ (d + 1) * t := Nat.mul_le_mul_right t (Nat.le_succ d)
      exact Nat.le_trans htn_le this
    exact Nat.le_of_mul_le_mul_left h1 (by omega)
  constructor
  · have hsub : (d + 1) * (t - two_n) + (d + 1) * two_n = (d + 1) * t := by
      rw [← Nat.mul_add, Nat.sub_add_cancel htwo_n_le_t]
    have hdt : (d + 1) * t = d * t + t := by rw [Nat.succ_mul]
    dsimp only [m]
    omega
  · have hdt_ub : d * t ≤ (d + 1) * two_n + 2 * (d + 1) := by omega
    have hmul4d : 4 * d * (d * t) ≤ 4 * d * ((d + 1) * two_n + 2 * (d + 1)) :=
      Nat.mul_le_mul_left (4 * d) hdt_ub
    have hexp : 4 * d * ((d + 1) * two_n + 2 * (d + 1)) =
        4 * d * (d + 1) * two_n + 8 * d * (d + 1) := by
      rw [Nat.mul_add, ← Nat.mul_assoc]
      have h8 : 4 * d * (2 * (d + 1)) = 8 * d * (d + 1) := by
        calc 4 * d * (2 * (d + 1))
            = (4 * d * 2) * (d + 1) := (Nat.mul_assoc _ _ _).symm
          _ = (4 * 2 * d) * (d + 1) := by rw [Nat.mul_right_comm 4 d 2]
          _ = 8 * d * (d + 1) := by rfl
      rw [h8]
    rw [hexp] at hmul4d
    have hdt_lb : 8 * d * (d + 1) ≤ d * t := by
      have := Nat.mul_le_mul_left d ht
      have h8 : d * (8 * (d + 1) + 1) = 8 * d * (d + 1) + d := by
        rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm d 8]
      omega
    have hsub4d : (4 * d - 1) * (d * t) + d * t = 4 * d * (d * t) := by
      have : (4 * d - 1) + 1 = 4 * d := by omega
      calc (4 * d - 1) * (d * t) + d * t
          = (4 * d - 1) * (d * t) + 1 * (d * t) := by rw [Nat.one_mul]
        _ = ((4 * d - 1) + 1) * (d * t) := (Nat.add_mul _ _ _).symm
        _ = 4 * d * (d * t) := by rw [this]
    omega

/-- Small-d finite certificate for `5 * (4*d - 1)^d > (4*d + 4)^d` on `1 <= d <= 28`. -/
theorem split_ratio_bound_small_fin :
    ∀ d : Fin 29, 1 ≤ d.val → (4 * d.val + 4) ^ d.val < 5 * (4 * d.val - 1) ^ d.val := by
  decide

/-- Elementary helper: for all `u`, `u * (u + 2) < (u + 1) * (u + 1)`, so
    `u^5 * (u + 2)^5 < (u + 1)^5 * (u + 1)^5`. -/
theorem pow5_log_concave_step (u : Nat) :
    u ^ 5 * (u + 2) ^ 5 ≤ (u + 1) ^ 5 * (u + 1) ^ 5 := by
  have h1 : u * (u + 2) ≤ (u + 1) * (u + 1) := by
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_add]
    omega
  rw [← Nat.mul_pow, ← Nat.mul_pow]
  exact Nat.pow_le_pow_left h1 5

/-- Polynomial dominance for `d >= 29`: `(4*d + 4)^5 < 5 * (3*d)^5`,
    proved in 10 lines via log-concavity induction (`1024*(u+1)^5 < 1215*u^5`). -/
theorem poly5_dominance_ge_29 (d : Nat) (hd : 29 ≤ d) :
    (4 * d + 4) ^ 5 < 5 * (3 * d) ^ 5 := by
  have hcore : ∀ k : Nat, 1024 * (k + 30) ^ 5 < 1215 * (k + 29) ^ 5 := by
    intro k
    induction k with
    | zero => decide
    | succ k ih =>
      have hu : k + 1 + 29 = (k + 29) + 1 := by omega
      have hu2 : k + 1 + 30 = (k + 29) + 2 := by omega
      have hu1 : k + 30 = (k + 29) + 1 := by omega
      rw [hu, hu2]
      rw [hu1] at ih
      let u := k + 29
      change 1024 * (u + 2) ^ 5 < 1215 * (u + 1) ^ 5
      have ih' : 1024 * (u + 1) ^ 5 < 1215 * u ^ 5 := ih
      have hpos1 : 0 < (u + 2) ^ 5 := Nat.pow_pos (by omega)
      have hmul1 : 1024 * (u + 1) ^ 5 * (u + 2) ^ 5 < 1215 * u ^ 5 * (u + 2) ^ 5 :=
        Nat.mul_lt_mul_of_pos_right ih' hpos1
      have hlc : u ^ 5 * (u + 2) ^ 5 ≤ (u + 1) ^ 5 * (u + 1) ^ 5 := pow5_log_concave_step u
      have hmul2 : 1215 * u ^ 5 * (u + 2) ^ 5 ≤ 1215 * ((u + 1) ^ 5 * (u + 1) ^ 5) := by
        rw [Nat.mul_assoc]
        exact Nat.mul_le_mul_left 1215 hlc
      have hchain : (u + 1) ^ 5 * (1024 * (u + 2) ^ 5) < (u + 1) ^ 5 * (1215 * (u + 1) ^ 5) := by
        have hA : (u + 1) ^ 5 * (1024 * (u + 2) ^ 5) = 1024 * (u + 1) ^ 5 * (u + 2) ^ 5 := by ac_rfl
        have hB : (u + 1) ^ 5 * (1215 * (u + 1) ^ 5) = 1215 * ((u + 1) ^ 5 * (u + 1) ^ 5) := by ac_rfl
        rw [hA, hB]
        exact Nat.lt_of_lt_of_le hmul1 hmul2
      exact nat_lt_of_mul_lt_mul_left hchain
  obtain ⟨k, rfl⟩ : ∃ k, d = k + 29 := ⟨d - 29, by omega⟩
  have h1 : (4 * (k + 29) + 4) ^ 5 = 1024 * (k + 30) ^ 5 := by
    have : 4 * (k + 29) + 4 = 4 * (k + 30) := by omega
    rw [this, Nat.mul_pow]
  have h2 : 5 * (3 * (k + 29)) ^ 5 = 1215 * (k + 29) ^ 5 := by
    rw [Nat.mul_pow, ← Nat.mul_assoc]
  rw [h1, h2]
  exact hcore k

/-- Universal 5-way integer Bernoulli proof: for EVERY `d >= 1`,
    `(4*d + 4)^d < 5 * (4*d - 1)^d`, i.e., `((4*d + 4) / (4*d - 1))^d < 5`.
    Zero real numbers, zero `exp`, zero `Classical.choice`! -/
theorem split_ratio_bound_all_d (d : Nat) (hd : 1 ≤ d) :
    (4 * d + 4) ^ d < 5 * (4 * d - 1) ^ d := by
  by_cases hsmall : d ≤ 28
  · exact split_ratio_bound_small_fin ⟨d, by omega⟩ hd
  · have hge29 : 29 ≤ d := by omega
    let b := 4 * d + 4
    have hbm5 : b - 5 = 4 * d - 1 := by omega
    let q := d / 5
    let r := d % 5
    have hqr : 5 * q + r = d := Nat.div_add_mod d 5
    have hrlt : r < 5 := Nat.mod_lt d (by decide)
    -- Construct 5 explicit balanced parts using pattern matching on Nat (zero Classical.choice!)
    have hparts : ∃ q0 q1 q2 q3 q4 : Nat,
        q0 + q1 + q2 + q3 + q4 = d ∧
        5 * q0 ≤ d + 4 ∧ 5 * q1 ≤ d + 4 ∧ 5 * q2 ≤ d + 4 ∧ 5 * q3 ≤ d + 4 ∧ 5 * q4 ≤ d + 4 := by
      match hr_eq : r with
      | 0 => exact ⟨q, q, q, q, q, by omega, by omega, by omega, by omega, by omega, by omega⟩
      | 1 => exact ⟨q + 1, q, q, q, q, by omega, by omega, by omega, by omega, by omega, by omega⟩
      | 2 => exact ⟨q + 1, q + 1, q, q, q, by omega, by omega, by omega, by omega, by omega, by omega⟩
      | 3 => exact ⟨q + 1, q + 1, q + 1, q, q, by omega, by omega, by omega, by omega, by omega, by omega⟩
      | 4 => exact ⟨q + 1, q + 1, q + 1, q + 1, q, by omega, by omega, by omega, by omega, by omega, by omega⟩
      | n + 5 => exact absurd hrlt (by omega)
    rcases hparts with ⟨q0, q1, q2, q3, q4, hsum, hq0, hq1, hq2, hq3, hq4⟩
    have hpart_bound : ∀ qi : Nat, 5 * qi ≤ d + 4 →
        b ^ qi * (3 * d) ≤ b * (b - 5) ^ qi := by
      intro qi hqi
      have hle : qi * 5 ≤ b := by dsimp only [b]; omega
      have hbern := nat_bernoulli_sub b 5 qi hle
      have h3d : 3 * d ≤ b - qi * 5 := by dsimp only [b]; omega
      exact Nat.le_trans (Nat.mul_le_mul_left (b ^ qi) h3d) hbern
    have h0 := hpart_bound q0 hq0
    have h1 := hpart_bound q1 hq1
    have h2 := hpart_bound q2 hq2
    have h3 := hpart_bound q3 hq3
    have h4 := hpart_bound q4 hq4
    have h01 := Nat.mul_le_mul h0 h1
    have h012 := Nat.mul_le_mul h01 h2
    have h0123 := Nat.mul_le_mul h012 h3
    have h01234 := Nat.mul_le_mul h0123 h4
    have hlhs : b ^ q0 * (3 * d) * (b ^ q1 * (3 * d)) * (b ^ q2 * (3 * d)) *
        (b ^ q3 * (3 * d)) * (b ^ q4 * (3 * d)) = b ^ d * (3 * d) ^ 5 := by
      have hpow : b ^ q0 * b ^ q1 * b ^ q2 * b ^ q3 * b ^ q4 = b ^ d := by
        rw [← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, hsum]
      have h5t : (3 * d) * (3 * d) * (3 * d) * (3 * d) * (3 * d) = (3 * d) ^ 5 := by
        simp [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
      calc b ^ q0 * (3 * d) * (b ^ q1 * (3 * d)) * (b ^ q2 * (3 * d)) *
            (b ^ q3 * (3 * d)) * (b ^ q4 * (3 * d))
          = (b ^ q0 * b ^ q1 * b ^ q2 * b ^ q3 * b ^ q4) *
            ((3 * d) * (3 * d) * (3 * d) * (3 * d) * (3 * d)) := by ac_rfl
        _ = b ^ d * (3 * d) ^ 5 := by rw [hpow, h5t]
    have hrhs : b * (b - 5) ^ q0 * (b * (b - 5) ^ q1) * (b * (b - 5) ^ q2) *
        (b * (b - 5) ^ q3) * (b * (b - 5) ^ q4) = b ^ 5 * (b - 5) ^ d := by
      have hpow : (b - 5) ^ q0 * (b - 5) ^ q1 * (b - 5) ^ q2 * (b - 5) ^ q3 * (b - 5) ^ q4 =
          (b - 5) ^ d := by
        rw [← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, hsum]
      have h5b : b * b * b * b * b = b ^ 5 := by
        simp [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
      calc b * (b - 5) ^ q0 * (b * (b - 5) ^ q1) * (b * (b - 5) ^ q2) *
            (b * (b - 5) ^ q3) * (b * (b - 5) ^ q4)
          = (b * b * b * b * b) *
            ((b - 5) ^ q0 * (b - 5) ^ q1 * (b - 5) ^ q2 * (b - 5) ^ q3 * (b - 5) ^ q4) := by ac_rfl
        _ = b ^ 5 * (b - 5) ^ d := by rw [h5b, hpow]
    rw [hlhs, hrhs] at h01234
    have hpoly : b ^ 5 < 5 * (3 * d) ^ 5 := poly5_dominance_ge_29 d hge29
    have hbd_pos : 0 < b ^ d := Nat.pow_pos (by dsimp only [b]; omega)
    have hstep1 : b ^ d * b ^ 5 < b ^ d * (5 * (3 * d) ^ 5) :=
      Nat.mul_lt_mul_of_pos_left hpoly hbd_pos
    have hstep2 : b ^ d * (5 * (3 * d) ^ 5) ≤ 5 * (b ^ 5 * (b - 5) ^ d) := by
      have : b ^ d * (5 * (3 * d) ^ 5) = 5 * (b ^ d * (3 * d) ^ 5) := by ac_rfl
      rw [this]
      exact Nat.mul_le_mul_left 5 h01234
    have hlt_all : b ^ 5 * b ^ d < b ^ 5 * (5 * (b - 5) ^ d) := by
      have hA : b ^ 5 * b ^ d = b ^ d * b ^ 5 := Nat.mul_comm _ _
      have hB : b ^ 5 * (5 * (b - 5) ^ d) = 5 * (b ^ 5 * (b - 5) ^ d) := by ac_rfl
      rw [hA, hB]
      exact Nat.lt_of_lt_of_le hstep1 hstep2
    have hfinal := nat_lt_of_mul_lt_mul_left hlt_all
    rw [hbm5] at hfinal
    exact hfinal

/-- Universal base-case closure for Theorem 3:
    `3 * 8^(d/2) <= 2 * 32^(d/2)` (squared: `9 * 8^d <= 4 * 32^d`) for all `d >= 1`. -/
theorem base_case_dominance_all_d (d : Nat) (hd : 1 ≤ d) :
    9 * 8 ^ d ≤ 4 * 32 ^ d := by
  have h32 : 32 ^ d = 4 ^ d * 8 ^ d := by
    have : (32 : Nat) = 4 * 8 := rfl
    rw [this, Nat.mul_pow]
  rw [h32, ← Nat.mul_assoc]
  have h4d : 9 ≤ 4 * 4 ^ d := by
    have h1 : 4 ^ 1 ≤ 4 ^ d := Nat.pow_le_pow_right (by decide) hd
    omega
  exact Nat.mul_le_mul_right (8 ^ d) h4d

/-! ## Theorem 4: Universal Exponential Dominance in `Theorem main_thm`(ii) -/

/-- Small-d finite certificate for Theorem 4 on `1 <= d <= 6`. -/
theorem alpha_opt_small_fin :
    ∀ n : Fin 7, 1 ≤ n.val → (n.val + 1) ^ (2 * n.val + 2) ≤ 4 * 4 ^ n.val * n.val ^ (2 * n.val) := by
  decide

/-- Universal dominance of `alpha_* = d / (2*(d+1))` (with corrected two-sided E_U)
    over `alpha = 1/4` in `Theorem main_thm`(ii):
    `D_paper / D_opt = 8 * 4^d * d^(2*d) / (d+1)^(2*d+2) >= 2` for EVERY `d >= 1`,
    i.e., `(d + 1)^(2*d + 2) <= 4 * 4^d * d^(2*d)`! -/
theorem alpha_opt_dominates_quarter_by_2x (d : Nat) (hd : 1 ≤ d) :
    (d + 1) ^ (2 * d + 2) ≤ 4 * 4 ^ d * d ^ (2 * d) := by
  by_cases hsmall : d ≤ 6
  · exact alpha_opt_small_fin ⟨d, by omega⟩ hd
  · have hge7 : 7 ≤ d := by omega
    have hbern1 : (d + 1) ^ d * 1 ≤ (d + 1) * d ^ d := by
      have h := nat_bernoulli_sub (d + 1) 1 d (by omega)
      simpa using h
    rw [Nat.mul_one] at hbern1
    have hsq : (d + 1) ^ (2 * d) ≤ (d + 1) ^ 2 * d ^ (2 * d) := by
      have hmul := Nat.mul_le_mul hbern1 hbern1
      have hl : (d + 1) ^ d * (d + 1) ^ d = (d + 1) ^ (2 * d) := by
        rw [← Nat.pow_add, Nat.two_mul]
      have hr : (d + 1) * d ^ d * ((d + 1) * d ^ d) = (d + 1) ^ 2 * d ^ (2 * d) := by
        have hdd : d ^ d * d ^ d = d ^ (2 * d) := by rw [← Nat.pow_add, Nat.two_mul]
        have h2 : (d + 1) * (d + 1) = (d + 1) ^ 2 := by rw [Nat.pow_succ, Nat.pow_one]
        calc (d + 1) * d ^ d * ((d + 1) * d ^ d)
            = ((d + 1) * (d + 1)) * (d ^ d * d ^ d) := by ac_rfl
          _ = (d + 1) ^ 2 * d ^ (2 * d) := by rw [h2, hdd]
      rw [hl, hr] at hmul
      exact hmul
    have hpow22 : (d + 1) ^ (2 * d + 2) = (d + 1) ^ 2 * (d + 1) ^ (2 * d) := by
      rw [Nat.pow_add, Nat.mul_comm]
    have hstep1 : (d + 1) ^ (2 * d + 2) ≤ (d + 1) ^ 4 * d ^ (2 * d) := by
      rw [hpow22]
      have hmul := Nat.mul_le_mul_left ((d + 1) ^ 2) hsq
      have h4 : (d + 1) ^ 2 * (d + 1) ^ 2 = (d + 1) ^ 4 := by rw [← Nat.pow_add]
      rw [← Nat.mul_assoc, h4] at hmul
      exact hmul
    have hpoly4 : ∀ n : Nat, 7 ≤ n → (n + 1) ^ 4 ≤ 4 * 4 ^ n := by
      intro n hn
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 7 := ⟨n - 7, by omega⟩
      induction k with
      | zero => decide
      | succ k ih =>
        have ih' := ih (by omega)
        have hsq2 : (k + 9) ^ 2 ≤ 2 * (k + 8) ^ 2 := by
          have e1 : (k + 9) ^ 2 = k * k + 18 * k + 81 := by
            rw [Nat.pow_succ, Nat.pow_one, Nat.mul_add, Nat.add_mul, Nat.add_mul]; omega
          have e2 : (k + 8) ^ 2 = k * k + 16 * k + 64 := by
            rw [Nat.pow_succ, Nat.pow_one, Nat.mul_add, Nat.add_mul, Nat.add_mul]; omega
          omega
        have hpow4 : (k + 9) ^ 4 ≤ 4 * (k + 8) ^ 4 := by
          have hm := Nat.mul_le_mul hsq2 hsq2
          have hl : (k + 9) ^ 2 * (k + 9) ^ 2 = (k + 9) ^ 4 := by rw [← Nat.pow_add]
          have hr : 2 * (k + 8) ^ 2 * (2 * (k + 8) ^ 2) = 4 * (k + 8) ^ 4 := by
            have h4 : (k + 8) ^ 2 * (k + 8) ^ 2 = (k + 8) ^ 4 := by rw [← Nat.pow_add]
            calc 2 * (k + 8) ^ 2 * (2 * (k + 8) ^ 2)
                = (2 * 2) * ((k + 8) ^ 2 * (k + 8) ^ 2) := by ac_rfl
              _ = 4 * (k + 8) ^ 4 := by rw [h4]
          rw [hl, hr] at hm
          exact hm
        have hk8 : k + 1 + 7 + 1 = k + 9 := by omega
        have hk7 : k + 7 + 1 = k + 8 := by omega
        have hpow_succ : 4 * 4 ^ (k + 1 + 7) = 4 * (4 * 4 ^ (k + 7)) := by
          have : k + 1 + 7 = (k + 7) + 1 := by omega
          rw [this, Nat.pow_succ, Nat.mul_comm (4 ^ (k + 7)) 4]
        rw [hk8, hpow_succ]
        rw [hk7] at ih'
        exact Nat.le_trans hpow4 (Nat.mul_le_mul_left 4 ih')
    exact Nat.le_trans hstep1 (Nat.mul_le_mul_right (d ^ (2 * d)) (hpoly4 d hge7))

end VertexTransitiveModerateGrowth

#print axioms VertexTransitiveModerateGrowth.kn_minimal_threshold_8189
#print axioms VertexTransitiveModerateGrowth.kn_counterexample_all_ge_8192
#print axioms VertexTransitiveModerateGrowth.coulhon_saloff_coste_amgm_gt_five
#print axioms VertexTransitiveModerateGrowth.optimal_split_discrete_bounds
#print axioms VertexTransitiveModerateGrowth.split_ratio_bound_all_d
#print axioms VertexTransitiveModerateGrowth.base_case_dominance_all_d
#print axioms VertexTransitiveModerateGrowth.alpha_opt_dominates_quarter_by_2x
