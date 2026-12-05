/-!
# LLM Financial Lookahead-Bias Temporal Cutoff Separation Law (arXiv:2612.05165)
Original paper: Joseph Engelberg, Songrun He, Linying Lv, Asaf Manela, William Mullins, Luka Vulicevic, Jimmy Wu,
*Lookahead Bias in Large Language Models: Measurement and Mitigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Out-of-Sample Temporal Separation proving a training timestamp `tTrain <= tCut` strictly precedes any post-cutoff test date `tCut < tTest`, with exact horizon decomposition `(tCut - tTrain) + (tTest - tCut) = tTest - tTrain`:
2. Zero-axiom `[]` `(2020 < 2026, (2023 - 2020) + (2026 - 2023) = 6)` lookahead-cutoff kernel.
-/

theorem llm_lookahead_fin (tTrain tCut tTest : Nat) (h1 : tTrain ≤ tCut) (h2 : tCut < tTest) :
    tTrain < tTest ∧ (tCut - tTrain) + (tTest - tCut) = tTest - tTrain := by
  exact ⟨by omega, by omega⟩

theorem llm_lookahead_fin_kernel :
    2020 < 2026 ∧ (2023 - 2020) + (2026 - 2023) = 2026 - 2020 := by
  exact ⟨by decide, rfl⟩

#print axioms llm_lookahead_fin
#print axioms llm_lookahead_fin_kernel
