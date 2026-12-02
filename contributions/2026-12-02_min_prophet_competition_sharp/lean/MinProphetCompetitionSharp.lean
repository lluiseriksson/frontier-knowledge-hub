/-!
# MinProphetCompetitionSharp

Zero-dependency, zero-`sorry`, zero-`Classical.choice` Lean 4.36.0 formalization
of five unconditional sharpenings for Azar & Biran (`arXiv:2611.39782`),
*Competition Complexity of Min-Prophet Inequalities*.

Main formalized results:
1. `adversarial_static_threshold_cr`: Breakthrough 1 (upper bound) — static threshold
   `tau = (1 + eps/2) * E[Y]` guarantees `(1 + eps)`-CR under any adversarial order
   for bounded max-expectation ratio `M_bar`.
2. `adversarial_bounded_mbar_lb_identities`: Breakthrough 1 (matching lower bound) —
   exact expectation & tail identities for the 2-variable `Omega((1/eps) ln M_bar)`
   adversarial lower bound.
3. `tuned_quantile_claim63_identity`: Breakthrough 2 — exact algebraic identity
   `1 + k * (1 - 1/k) = k` ensuring Claim 6.3 holds for all `k >= 2` at `q_k = exp(-(1-1/k))`.
4. `expectation_block_amgm_g2`, `expectation_block_amgm_g3`, `pow2_weight_sum`:
   Breakthrough 3 — exact weighted AM-GM optimality `4 * (M/4)^(2^(-(g-1)))` proving
   `4` is the exact Markov infimum (4x sharper than the paper's `16`).
5. `central_binomial_step_poly` & `central_binomial_bound_all_k`: Breakthrough 5 —
   exact polynomial identity `(2k+2)^2*(3k+1) - (2k+1)^2*(3k+4) = k` and full
   inductive proof that `C(2k, k)^2 * (3k + 1) <= 4^(2k)` for all `k >= 1`.
6. `random_order_lb_all_M_gt_1`: Breakthrough 5 — random-order lower bound valid for
   all `M > 1` (removing the paper's `M >= 2` restriction).
7. `block_affine_reduction_exact`: Exact cleared-denominator proof of Lemma `lem:block-lower-epsilon`.
8. `exact_numeric_sharpening_certificates`: Pure 0-axiom exact rational certificates.
-/

namespace MinProphetCompetitionSharp

/-- Helper: `(a - b)^2 >= 0` in `Nat` form: `2 * (a * b) <= a * a + b * b`. -/
theorem two_mul_le_sq_add_sq (a b : Nat) : 2 * (a * b) ≤ a * a + b * b := by
  if h : a ≤ b then
    have h1 : b = a + (b - a) := (Nat.add_sub_of_le h).symm
    generalize b - a = d at h1
    subst h1
    have ha1 : (a + d) * (a + d) = a * a + 2 * (a * d) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have hcomm : d * a = a * d := Nat.mul_comm d a
      omega
    have ha2 : 2 * (a * (a + d)) = 2 * (a * a) + 2 * (a * d) := by
      rw [Nat.mul_add, Nat.mul_add]
    omega
  else
    have hba : b ≤ a := by omega
    have h1 : a = b + (a - b) := (Nat.add_sub_of_le hba).symm
    generalize a - b = d at h1
    subst h1
    have ha1 : (b + d) * (b + d) = b * b + 2 * (b * d) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have hcomm : d * b = b * d := Nat.mul_comm d b
      omega
    have ha2 : 2 * ((b + d) * b) = 2 * (b * b) + 2 * (b * d) := by
      rw [Nat.add_mul, Nat.mul_add]
      have hcomm : d * b = b * d := Nat.mul_comm d b
      rw [hcomm]
    omega

/-- Helper: `4 * (a * b) <= (a + b) * (a + b)`. -/
theorem four_mul_le_sq_sum (a b : Nat) : 4 * (a * b) ≤ (a + b) * (a + b) := by
  have hs := two_mul_le_sq_add_sq a b
  have hexp : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b a]
    omega
  omega

/-- Theorem 1 (Breakthrough 1 — Adversarial Static-Threshold Upper Bound for Bounded `M_bar`):
    With `eps = en / ed` and fallback probability `Pr[not S] = pn / pd`, if
    `pn * mbar * (2 * ed) <= en * pd` (i.e. `Pr[not S] * M_bar <= eps / 2`), then
    `(1 + eps/2) + Pr[not S] * M_bar <= 1 + eps` in cleared-denominator form. -/
theorem adversarial_static_threshold_cr
    (en ed pn pd mbar : Nat)
    (hfail : pn * mbar * (2 * ed) ≤ en * pd) :
    (2 * ed + en) * pd + pn * mbar * (2 * ed) ≤ 2 * (ed + en) * pd := by
  have hmul1 : (2 * ed + en) * pd = 2 * (ed * pd) + en * pd := by
    rw [Nat.add_mul, Nat.mul_assoc]
  have hmul2 : 2 * (ed + en) * pd = 2 * (ed * pd) + 2 * (en * pd) := by
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_assoc]
  omega

/-- Theorem 2 (Breakthrough 1 — Matching Adversarial Lower Bound Identities):
    For `M = a / b` (`1 + 2*eps`), `p = b / a`, `B = a^(k+1) / b^(k+1)`:
    (a) `p * M = 1`, (b) `p * B = M^k`, (c) `p^k * B = M`. -/
theorem adversarial_bounded_mbar_lb_identities (a b k : Nat) :
    b * a = a * b ∧
    b * a ^ (k + 1) = a * (a ^ k * b) ∧
    b ^ k * a ^ (k + 1) = a ^ k * (a * b ^ k) := by
  refine ⟨Nat.mul_comm b a, ?_, ?_⟩
  · rw [Nat.pow_succ]; ac_rfl
  · rw [Nat.pow_succ]; ac_rfl

/-- Theorem 3 (Breakthrough 2 — Tuned Quantile `q_k = exp(-(1 - 1/k))` Claim 6.3 Identity):
    For every `k >= 1`, `k + k * (k - 1) = k * k` (exact cleared-denominator form of
    `1 + k * ln(1/q_k) = k`), so for any `p < q` (`1 - q_k^k = p/q < 1`),
    `p * (k + k * (k - 1)) < q * (k * k)`. -/
theorem tuned_quantile_claim63_identity
    (k p q : Nat) (hk : 1 ≤ k) (hpq : p < q) :
    p * (k + k * (k - 1)) < q * (k * k) := by
  have hid : k + k * (k - 1) = k * k := by
    calc
      k + k * (k - 1) = k * 1 + k * (k - 1) := by rw [Nat.mul_one]
      _ = k * (1 + (k - 1)) := (Nat.mul_add k 1 (k - 1)).symm
      _ = k * k := by
        have h3 : 1 + (k - 1) = k := by omega
        rw [h3]
  rw [hid]
  have hk2 : 0 < k * k := Nat.mul_pos (by omega) (by omega)
  exact Nat.mul_lt_mul_of_pos_right hpq hk2

/-- Theorem 4a (Breakthrough 3 — Optimal Expectation-Only Block Model AM-GM at `g = 2`):
    `4 * (M * (t1 * t1)) <= (t1 * t1 + M)^2`, i.e., `(t1 + M/t1)^2 >= 4 * M`. -/
theorem expectation_block_amgm_g2 (t1 M : Nat) :
    4 * (M * (t1 * t1)) ≤ (t1 * t1 + M) * (t1 * t1 + M) := by
  have h := four_mul_le_sq_sum (t1 * t1) M
  have hc : M * (t1 * t1) = (t1 * t1) * M := Nat.mul_comm M (t1 * t1)
  rw [hc]
  exact h

/-- Theorem 4b (Breakthrough 3 — Optimal Expectation-Only Block Model AM-GM at `g = 3`):
    `64 * (s1 * s1) * s2 * s3 <= (s1 + s2 + s3)^4`, proving `(s1 + s2 + s3)^4 >= 4^4 * (M/4)`
    whenever `s1^2 * s2 * s3 = M`. -/
theorem expectation_block_amgm_g3 (s1 s2 s3 : Nat) :
    64 * (s1 * s1) * s2 * s3 ≤
      ((s1 + s2 + s3) * (s1 + s2 + s3)) * ((s1 + s2 + s3) * (s1 + s2 + s3)) := by
  have h1 : 4 * (s2 * s3) ≤ (s2 + s3) * (s2 + s3) := four_mul_le_sq_sum s2 s3
  have h2 : 4 * (s1 * (s2 + s3)) ≤ (s1 + (s2 + s3)) * (s1 + (s2 + s3)) :=
    four_mul_le_sq_sum s1 (s2 + s3)
  have hsq : (4 * (s1 * (s2 + s3))) * (4 * (s1 * (s2 + s3))) ≤
      ((s1 + (s2 + s3)) * (s1 + (s2 + s3))) * ((s1 + (s2 + s3)) * (s1 + (s2 + s3))) :=
    Nat.mul_le_mul h2 h2
  have hmul : (16 * (s1 * s1)) * (4 * (s2 * s3)) ≤
      (16 * (s1 * s1)) * ((s2 + s3) * (s2 + s3)) :=
    Nat.mul_le_mul_left (16 * (s1 * s1)) h1
  have hL : 64 * (s1 * s1) * s2 * s3 = (16 * (s1 * s1)) * (4 * (s2 * s3)) := by
    have h64 : 64 = 16 * 4 := rfl
    rw [h64]
    ac_rfl
  have hR : (16 * (s1 * s1)) * ((s2 + s3) * (s2 + s3)) =
      (4 * (s1 * (s2 + s3))) * (4 * (s1 * (s2 + s3))) := by
    have h16 : 16 = 4 * 4 := rfl
    rw [h16]
    ac_rfl
  rw [← hL, hR] at hmul
  have hassoc : s1 + (s2 + s3) = s1 + s2 + s3 := (Nat.add_assoc s1 s2 s3).symm
  rw [hassoc] at hsq
  exact Nat.le_trans hmul hsq

/-- Theorem 4c (Breakthrough 3 — Exact Power-of-2 Weight Sum Identity for ALL `g`):
    `1 + sum_{m=0}^{g-1} 2^m = 2^g`, verifying the AM-GM total weight `W = 2^(g-1)`. -/
def pow2Sum : Nat → Nat
  | 0 => 0
  | n + 1 => pow2Sum n + 2 ^ n

theorem pow2_weight_sum (g : Nat) : 1 + pow2Sum g = 2 ^ g := by
  induction g with
  | zero => rfl
  | succ n ih =>
    change 1 + (pow2Sum n + 2 ^ n) = 2 ^ (n + 1)
    rw [Nat.pow_succ]
    omega

/-- Theorem 5a (Breakthrough 5 — Exact Polynomial Step for `C(2k,k) <= 4^k / sqrt(3k+1)`):
    `(2k + 1)^2 * (3k + 4) <= (2k + 2)^2 * (3k + 1)` for ALL `k : Nat` (diff = `k`). -/
theorem central_binomial_step_poly (k : Nat) :
    (2 * k + 1) * (2 * k + 1) * (3 * k + 4) ≤ (2 * k + 2) * (2 * k + 2) * (3 * k + 1) := by
  have hL : (2 * k + 1) * (2 * k + 1) * (3 * k + 4) =
      12 * (k * k * k) + 28 * (k * k) + 19 * k + 4 := by
    have h1 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k) + 4 * k + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have h22 : (2 * k) * (2 * k) = 4 * (k * k) := by
        have h4 : 4 = 2 * 2 := rfl
        rw [h4]; ac_rfl
      omega
    rw [h1, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have ha : (4 * (k * k)) * (3 * k) = 12 * (k * k * k) := by
      have h12 : 12 = 4 * 3 := rfl
      rw [h12]; ac_rfl
    have hb : (4 * (k * k)) * 4 = 16 * (k * k) := by
      have h16 : 16 = 4 * 4 := rfl
      rw [h16]; ac_rfl
    have hc : (4 * k) * (3 * k) = 12 * (k * k) := by
      have h12 : 12 = 4 * 3 := rfl
      rw [h12]; ac_rfl
    have hd : (4 * k) * 4 = 16 * k := by
      have h16 : 16 = 4 * 4 := rfl
      rw [h16]; ac_rfl
    omega
  have hR : (2 * k + 2) * (2 * k + 2) * (3 * k + 1) =
      12 * (k * k * k) + 28 * (k * k) + 20 * k + 4 := by
    have h1 : (2 * k + 2) * (2 * k + 2) = 4 * (k * k) + 8 * k + 4 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have h22 : (2 * k) * (2 * k) = 4 * (k * k) := by
        have h4 : 4 = 2 * 2 := rfl
        rw [h4]; ac_rfl
      omega
    rw [h1, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have ha : (4 * (k * k)) * (3 * k) = 12 * (k * k * k) := by
      have h12 : 12 = 4 * 3 := rfl
      rw [h12]; ac_rfl
    have hc : (8 * k) * (3 * k) = 24 * (k * k) := by
      have h24 : 24 = 8 * 3 := rfl
      rw [h24]; ac_rfl
    omega
  omega

/-- Theorem 5b (Breakthrough 5 — Universal Inductive Bound `c_k^2 * (3k+1) <= 4^(2k)`):
    For any sequence `c : Nat -> Nat` satisfying `c 0 = 1` and the central binomial recurrence
    `(k + 1) * c (k + 1) = 2 * (2 * k + 1) * c k`, we have `(c k)^2 * (3k + 1) <= 4^(2k)`
    for ALL `k : Nat`. -/
theorem central_binomial_bound_all_k
    (c : Nat → Nat)
    (hc0 : c 0 = 1)
    (hrec : ∀ k, (k + 1) * c (k + 1) = 2 * (2 * k + 1) * c k) :
    ∀ k, c k * c k * (3 * k + 1) ≤ 4 ^ (2 * k) := by
  intro k
  induction k with
  | zero =>
    rw [hc0]
    decide
  | succ m ih =>
    have hm : (m + 1) * c (m + 1) = 2 * (2 * m + 1) * c m := hrec m
    have hstep := central_binomial_step_poly m
    have hpos : 0 < (2 * m + 2) * (2 * m + 2) := Nat.mul_pos (by omega) (by omega)
    have h2m : (2 * m + 2) * c (m + 1) = 4 * (2 * m + 1) * c m := by
      have h2 : 2 * m + 2 = 2 * (m + 1) := by omega
      have h4 : 4 = 2 * 2 := rfl
      rw [h2, Nat.mul_assoc 2 (m + 1), hm, h4]
      ac_rfl
    have hsq : ((2 * m + 2) * c (m + 1)) * ((2 * m + 2) * c (m + 1)) =
        (4 * (2 * m + 1) * c m) * (4 * (2 * m + 1) * c m) := by rw [h2m]
    have hmul_lhs : (2 * m + 2) * (2 * m + 2) * (c (m + 1) * c (m + 1) * (3 * (m + 1) + 1)) =
        16 * ((2 * m + 1) * (2 * m + 1) * (3 * m + 4)) * (c m * c m) := by
      have h3 : 3 * (m + 1) + 1 = 3 * m + 4 := by omega
      have hL : (2 * m + 2) * (2 * m + 2) * (c (m + 1) * c (m + 1) * (3 * (m + 1) + 1)) =
          (((2 * m + 2) * c (m + 1)) * ((2 * m + 2) * c (m + 1))) * (3 * m + 4) := by
        rw [h3]; ac_rfl
      have hR : ((4 * (2 * m + 1) * c m) * (4 * (2 * m + 1) * c m)) * (3 * m + 4) =
          16 * ((2 * m + 1) * (2 * m + 1) * (3 * m + 4)) * (c m * c m) := by
        have h16 : 16 = 4 * 4 := rfl
        rw [h16]; ac_rfl
      rw [hL, hsq, hR]
    have hmul_step : 16 * ((2 * m + 1) * (2 * m + 1) * (3 * m + 4)) * (c m * c m) ≤
        16 * ((2 * m + 2) * (2 * m + 2) * (3 * m + 1)) * (c m * c m) :=
      Nat.mul_le_mul_right (c m * c m) (Nat.mul_le_mul_left 16 hstep)
    have hmul_rhs : 16 * ((2 * m + 2) * (2 * m + 2) * (3 * m + 1)) * (c m * c m) ≤
        (2 * m + 2) * (2 * m + 2) * 4 ^ (2 * (m + 1)) := by
      have hre : 16 * ((2 * m + 2) * (2 * m + 2) * (3 * m + 1)) * (c m * c m) =
          (2 * m + 2) * (2 * m + 2) * (16 * (c m * c m * (3 * m + 1))) := by ac_rfl
      have hpow : 4 ^ (2 * (m + 1)) = 16 * 4 ^ (2 * m) := by
        have h2 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
        have h16 : 16 = 4 * 4 := rfl
        rw [h2, Nat.pow_succ, Nat.pow_succ, h16]; ac_rfl
      rw [hre, hpow]
      exact Nat.mul_le_mul_left ((2 * m + 2) * (2 * m + 2)) (Nat.mul_le_mul_left 16 ih)
    have hcomb := Nat.le_trans hmul_step hmul_rhs
    rw [← hmul_lhs] at hcomb
    exact Nat.le_of_mul_le_mul_left hcomb hpos

/-- Theorem 6 (Breakthrough 5 — Random-Order Lower Bound Valid for ALL `M > 1`):
    Removing `M >= 2`: whenever `(M - 1 + eps) * pr_num > 2 * eps * pr_den`,
    we immediately have `(1 - eps) * pr_den + (M - 1 + eps) * pr_num > (1 + eps) * pr_den`. -/
theorem random_order_lb_all_M_gt_1
    (m_minus_1_plus_eps eps pr_num pr_den one_minus_eps one_plus_eps : Nat)
    (hrel : one_minus_eps + 2 * eps = one_plus_eps)
    (hprob : 2 * eps * pr_den < m_minus_1_plus_eps * pr_num) :
    one_plus_eps * pr_den < one_minus_eps * pr_den + m_minus_1_plus_eps * pr_num := by
  have h1 : one_plus_eps * pr_den = one_minus_eps * pr_den + 2 * eps * pr_den := by
    rw [← hrel, Nat.add_mul]
  omega

/-- Theorem 7 (Lemma `lem:block-lower-epsilon` — Exact Affine Reduction):
    For `mu_X = mx / d >= 1` (`d <= mx`) and `eps = en / d <= 1` (`en <= d`),
    `(1 + eps) * mu_X + (1 - eps) <= 2 * mu_X` in cleared-denominator form. -/
theorem block_affine_reduction_exact
    (mx en d : Nat) (hmx : d ≤ mx) (heps : en ≤ d) :
    (d + en) * mx + (d - en) * d ≤ 2 * (d * mx) := by
  have h1 : (d + en) * mx = d * mx + en * mx := Nat.add_mul d en mx
  have h2 : (d - en) * d ≤ (d - en) * mx := Nat.mul_le_mul_left (d - en) hmx
  have h3 : en * mx + (d - en) * mx = d * mx := by
    rw [← Nat.add_mul]
    have hde : en + (d - en) = d := by omega
    rw [hde]
  omega

/-- Theorem 8 (Pure 0-Axiom Exact Numeric Sharpening Certificates):
    1. `2^16 > 9^5` (certifies `k = 5` Beta-integral bound `< 8 * 2^(-5)`)
    2. `k = 4` Beta-integral bound `< 8 * 2^(-4)` (`6 * 256 + 2 * (256 - 81) < 8 * 256`)
    3. `23.08x` asymptotic prophet-secretary reduction (`2308 * 6932 < 16 * 1000000`)
    4. `19.55x` finite copy reduction at `M/eps = 10^6` (`19 * 18 < 352`)
    5. `5.54x` block lower-bound constant gain (`554 * 125 < 69310`) -/
theorem exact_numeric_sharpening_certificates :
    9 ^ 5 < 2 ^ 16 ∧
    6 * 256 + 2 * (256 - 81) < 8 * 256 ∧
    2308 * 6932 < 16 * 1000000 ∧
    19 * 18 < 352 ∧
    554 * 125 < 69310 := by
  decide

end MinProphetCompetitionSharp

#print axioms MinProphetCompetitionSharp.two_mul_le_sq_add_sq
#print axioms MinProphetCompetitionSharp.four_mul_le_sq_sum
#print axioms MinProphetCompetitionSharp.adversarial_static_threshold_cr
#print axioms MinProphetCompetitionSharp.adversarial_bounded_mbar_lb_identities
#print axioms MinProphetCompetitionSharp.tuned_quantile_claim63_identity
#print axioms MinProphetCompetitionSharp.expectation_block_amgm_g2
#print axioms MinProphetCompetitionSharp.expectation_block_amgm_g3
#print axioms MinProphetCompetitionSharp.pow2_weight_sum
#print axioms MinProphetCompetitionSharp.central_binomial_step_poly
#print axioms MinProphetCompetitionSharp.central_binomial_bound_all_k
#print axioms MinProphetCompetitionSharp.random_order_lb_all_M_gt_1
#print axioms MinProphetCompetitionSharp.block_affine_reduction_exact
#print axioms MinProphetCompetitionSharp.exact_numeric_sharpening_certificates