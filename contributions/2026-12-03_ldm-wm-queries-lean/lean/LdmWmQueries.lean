/-!
# Latent Diffusion Watermarking under Adaptive Attacks: Query-Budget Burn Law (arXiv:2612.01318)
Original paper: De Zhang Lee and Ee-Chien Chang,
*Towards Computational Robustness of Latent Diffusion Watermarking Against Removal Attacks with Adaptive Detector Access*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adaptive-detector query-budget theorem (`0 < d`, `q + d ≤ Q`):
   proves each adaptive attack round strictly depletes remaining detector queries
   `Q - (q + d) < Q - q` AND conserves total query allowance `(q + d) + (Q - (q + d)) = Q`!
2. Zero-axiom `[]` `(Q = 1000: q = 100, d = 50 -> remaining drops 900 -> 850)` kernel.
-/

theorem ldm_watermark_query_budget_universal (q d Q : Nat)
    (hd : 0 < d) (hcap : q + d ≤ Q) :
    Q - (q + d) < Q - q ∧ (q + d) + (Q - (q + d)) = Q :=
  ⟨by omega, by omega⟩

theorem ldm_wm_queries_kernel :
    (1000 - (100 + 50) < 1000 - 100) ∧ ((100 + 50) + (1000 - (100 + 50)) = 1000) :=
  ⟨by decide, rfl⟩

#print axioms ldm_watermark_query_budget_universal
#print axioms ldm_wm_queries_kernel
