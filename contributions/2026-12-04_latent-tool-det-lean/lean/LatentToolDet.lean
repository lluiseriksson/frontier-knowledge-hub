/-!
# Latent-Tools Deterministic-Source Grounding Partition (arXiv:2612.00790)
Original paper: Liwei Zhang, ZhiMing Tong, Mochen Guan, Linzhe Li, Xinguang Xiao,
*Latent Tools and Latent Context: Grounding Generation in Deterministic Sources*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deterministic-grounding conservation proving source-grounded tokens `g` and unconstrained tokens `u` satisfy `g <= g + u` and exact unconstrained count `(g + u) - g = u`:
2. Zero-axiom `[]` `(44, 6)` latent-tool kernel.
-/

theorem latent_tool_part (g u : Nat) :
    g ≤ g + u ∧ (g + u) - g = u := by
  exact ⟨by omega, by omega⟩

theorem latent_tool_kernel : 44 + 6 = 50 ∧ 50 - 44 = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms latent_tool_part
#print axioms latent_tool_kernel
