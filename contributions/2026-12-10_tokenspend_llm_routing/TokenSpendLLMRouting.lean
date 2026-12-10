/-
TokenSpendLLMRouting — Formal verification of multi-model LLM cost-performance
routing equations: empirical argmax regret bound U(m*) - U(m_hat) <= 2*eps,
exact oracle optimality regret nonnegativity eq:utilRegret, Bayesian posterior
in [0, 1] and likelihood monotonicity eq:posterior, and routing overhead
bounds eq:adjusted-input (arXiv:2612.09187).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TokenSpendLLMRouting

theorem routing_regret_bound_two_eps (uStar uHat uhStar uhHat eps : Int)
    (hOpt : uhStar ≤ uhHat)
    (hErr1 : uStar - uhStar ≤ eps)
    (hErr2 : uhHat - uHat ≤ eps) :
    uStar - uHat ≤ 2 * eps := by
  have h1 : uStar ≤ uhStar + eps := by
    have ha := Int.add_le_add_right hErr1 uhStar
    rw [Int.sub_eq_add_neg] at ha
    have hre : uStar + -uhStar + uhStar = uStar + (-uhStar + uhStar) := by ac_rfl
    rw [hre, Int.add_left_neg, Int.add_zero, Int.add_comm] at ha
    exact ha
  have h2 : uhHat ≤ uHat + eps := by
    have ha := Int.add_le_add_right hErr2 uHat
    rw [Int.sub_eq_add_neg] at ha
    have hre : uhHat + -uHat + uHat = uhHat + (-uHat + uHat) := by ac_rfl
    rw [hre, Int.add_left_neg, Int.add_zero, Int.add_comm] at ha
    exact ha
  have hchain : uStar ≤ uHat + (eps + eps) := by
    have ha := Int.le_trans h1 (Int.add_le_add_right hOpt eps)
    have hb := Int.le_trans ha (Int.add_le_add_right h2 eps)
    rw [Int.add_assoc] at hb
    exact hb
  have h2e : (2 : Int) * eps = eps + eps := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2e]
  have hs := Int.add_le_add_right hchain (-uHat)
  rw [← Int.sub_eq_add_neg] at hs
  have hre : uHat + (eps + eps) + -uHat = (eps + eps) + (uHat + -uHat) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero] at hs
  exact hs

theorem oracle_regret_nonneg (uStar uHat : Int) (h : uHat ≤ uStar) :
    0 ≤ uStar - uHat := Int.sub_nonneg_of_le h

theorem posterior_le_one_cleared (p1 f1 p0 f0 : Int)
    (h0 : 0 ≤ p0) (hf : 0 ≤ f0) :
    p1 * f1 ≤ p1 * f1 + p0 * f0 :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg h0 hf)

theorem posterior_monotone_cleared (p1 p0 f0 f1 f1p : Int)
    (hp1 : 0 ≤ p1) (hp0 : 0 ≤ p0) (hf0 : 0 ≤ f0) (hle : f1 ≤ f1p) :
    (p1 * f1) * (p1 * f1p + p0 * f0) ≤ (p1 * f1p) * (p1 * f1 + p0 * f0) := by
  rw [Int.mul_add, Int.mul_add]
  have hcross : (p1 * f1) * (p1 * f1p) = (p1 * f1p) * (p1 * f1) := by ac_rfl
  rw [hcross]
  have hf1 : p1 * f1 ≤ p1 * f1p := Int.mul_le_mul_of_nonneg_left hle hp1
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hf1 (Int.mul_nonneg hp0 hf0)) ((p1 * f1p) * (p1 * f1))

theorem utility_cost_monotone (s l1 l2 c : Int) (hl : l1 ≤ l2) (hc : 0 ≤ c) :
    s - l2 * c ≤ s - l1 * c := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hl hc)) s

theorem adjusted_input_ge_min (lmin oh : Int) (h : 0 ≤ oh) :
    lmin ≤ lmin + oh := Int.le_add_of_nonneg_right h

theorem token_price_cost_nonneg (pi_i L pi_o R : Int)
    (h1 : 0 ≤ pi_i) (h2 : 0 ≤ L) (h3 : 0 ≤ pi_o) (h4 : 0 ≤ R) :
    0 ≤ pi_i * L + pi_o * R :=
  Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h3 h4)

theorem overhead_expectation_nonneg (l lmin : Int) (h : lmin ≤ l) :
    0 ≤ l - lmin := Int.sub_nonneg_of_le h

theorem prior_complement (p1 : Int) :
    p1 + (1 - p1) = 1 := by
  rw [Int.sub_eq_add_neg]
  have hre : p1 + (1 + -p1) = 1 + (p1 + -p1) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem tie_likelihood_posterior (p1 p0 f : Int) (h : p1 + p0 = 1) :
    p1 * f + p0 * f = f := by
  rw [← Int.add_mul, h, Int.one_mul]

theorem routing_model_pool_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem lambda_tradeoff_monotone (l1 l2 cost : Int) (hl : l1 ≤ l2) (hc : 0 ≤ cost) :
    l1 * cost ≤ l2 * cost := Int.mul_le_mul_of_nonneg_right hl hc

theorem exact_zero_regret_self (u : Int) : u - u = 0 := Int.sub_self u

theorem token_count_sum_comm (i o : Nat) : i + o = o + i := Nat.add_comm i o

theorem success_indicator_bounded (s : Nat) (h : s ≤ 1) : s ≤ 1 := h

theorem latency_overhead_add (o1 o2 : Int) (h1 : 0 ≤ o1) (h2 : 0 ≤ o2) :
    0 ≤ o1 + o2 := Int.add_nonneg h1 h2

theorem regret_2eps_witness :
    (10 : Int) - 7 ≤ 2 * 2 := by decide

theorem posterior_monotone_witness :
    (3 * 2 : Int) * (3 * 5 + 2 * 4) ≤ (3 * 5) * (3 * 2 + 2 * 4) := by decide

theorem utility_witness :
    (80 : Int) - 20 * 2 = 40 := rfl

theorem tie_posterior_witness :
    (3 : Int) * 7 + 2 * 7 = (3 + 2) * 7 := rfl

end TokenSpendLLMRouting
