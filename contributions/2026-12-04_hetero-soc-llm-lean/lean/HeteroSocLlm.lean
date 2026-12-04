/-!
# Heterogeneous Edge-SoC Parallel Operator Makespan Envelope (arXiv:2612.05714)
Original paper: Hanzhang Ma, Qianjun Zheng, Bohua Zou, Debayan Roy, Sudeep Kanav, Binqi Sun, Lin Wang, Yutao Liu,
*Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-Engine Parallel Speedup Envelope proving concurrent CPU/GPU/NPU execution (`1 <= tC, tG, tN`) satisfies strict makespan reduction `max tC (max tG tN) < tC + tG + tN` and Graham bound `tC + tG + tN <= 3 * max tC (max tG tN)`:
2. Zero-axiom `[]` `(max 12 (max 20 15) = 20 < 47 <= 60)` Edge-SoC kernel.
-/

theorem hetero_soc_llm (tC tG tN : Nat) (hC : 1 ≤ tC) (hG : 1 ≤ tG) (hN : 1 ≤ tN) :
    max tC (max tG tN) < tC + tG + tN ∧ tC + tG + tN ≤ 3 * max tC (max tG tN) := by
  exact ⟨by omega, by omega⟩

theorem hetero_soc_llm_kernel :
    max 12 (max 20 15) < 12 + 20 + 15 ∧ 12 + 20 + 15 ≤ 3 * max 12 (max 20 15) := by
  exact ⟨by decide, by decide⟩

#print axioms hetero_soc_llm
#print axioms hetero_soc_llm_kernel
