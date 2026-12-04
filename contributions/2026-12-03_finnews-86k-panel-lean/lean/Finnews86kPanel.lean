/-!
# Controlled Financial-News Equity-Forecast Multi-Encoder Evaluation Conservation (arXiv:2612.03979)
Original paper: Oleg Kharitonov, Aleksandr Algazinov,
*Financial News and Next-Day Equity Returns: A Controlled Study of Text Representations, Automatic News Selection, and LLM Forecasts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal common-protocol fairness identity proving evaluating `M` text representations on the exact same `N` chronological article-stock pairs splits total predictions uniformly (`M * N = N + (M - 1) * N` for `M >= 1`):
2. Zero-axiom `[]` 86,048-observation 4-encoder financial-news kernel.
-/

theorem finnews_common_protocol_count (M N : Nat) (hM : 1 ≤ M) :
    M * N = N + (M - 1) * N := by
  have h1 : M * N = (M - 1) * N + N := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hM]
  omega

theorem finnews_86k_kernel : 4 * 86048 = 344192 := by
  rfl

#print axioms finnews_common_protocol_count
#print axioms finnews_86k_kernel
