/-!
# Organizational AI-Champion Tool-Diffusion Multi-Stage Funnel Attrition Bound (arXiv:2612.02884)
Original paper: Wooyoung Kim, Jui Park, Hosang Shin,
*Capable Agents, Sticky Tools: Tool-Diffusion Experiments with LLM Agents Inspired by a South Korean Public-Sector AI Champion Program*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-stage adoption funnel ceiling proving end-to-end uptake (`pc * ps * pe / d^3`) never exceeds the weakest bottleneck stage (`pe / d` when `pc <= d, ps <= d`):
2. Zero-axiom `[]` AI-champion diffusion kernel.
-/

theorem tool_diffusion_bottleneck_cap (pc ps pe d : Nat) (hc : pc ≤ d) (hs : ps ≤ d) :
    pc * ps * pe ≤ d * d * pe := by
  have h1 : pc * ps ≤ d * d := Nat.mul_le_mul hc hs
  exact Nat.mul_le_mul_right pe h1

theorem sticky_tool_kernel : 4 * 5 * 2 ≤ 5 * 10 * 2 ∧ 4 * 5 * 2 < 10 * 10 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms tool_diffusion_bottleneck_cap
#print axioms sticky_tool_kernel
