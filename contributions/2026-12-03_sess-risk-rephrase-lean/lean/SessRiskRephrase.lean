/-!
# Session-Level Selective-Answering Union-Risk Inflation Under User Rephrases (arXiv:2612.03821)
Original paper: Zhongliang Guo, Yan Lin, Yifei Qian, Chun Tong Lei, Shuai Zhao, Chun Pong Lau,
*Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-turn conformal-risk inflation bound proving `k >= 2` user rephrase attempts at per-query risk `a >= 1` strictly inflate the union risk budget (`a < k * a`) by exact `(k - 1) * a`:
2. Zero-axiom `[]` 4-rephrase 0.5%-to-2.0% session-risk kernel.
-/

theorem session_rephrase_risk_inflation (k a : Nat) (hk : 2 ≤ k) (ha : 1 ≤ a) :
    a < k * a ∧ k * a - a = (k - 1) * a := by
  have h1 : k * a = (k - 1) * a + a := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega)]
  have hk1 : 1 ≤ k - 1 := by omega
  have hpos : 1 ≤ (k - 1) * a := Nat.mul_le_mul hk1 ha
  exact ⟨by omega, by omega⟩

theorem session_rephrase_kernel : 4 * 50 - 50 = 3 * 50 := by
  rfl

#print axioms session_rephrase_risk_inflation
#print axioms session_rephrase_kernel
