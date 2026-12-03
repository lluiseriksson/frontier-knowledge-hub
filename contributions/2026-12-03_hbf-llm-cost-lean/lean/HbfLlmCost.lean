/-!
# High-Bandwidth Flash (`HBF`) for LLM Serving: Capacity Cost-Savings Scaling (arXiv:2612.03685)
Original paper: Taixin Li, Yuhan Que, Tianyu Liao, Zekai Chen, Xiangqi Dong, and Yu Wang,
*Is High-Bandwidth Flash Cost-Effective? A Cross-Layer Analysis of When and Where It Pays Off in LLM Serving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `HBF`-vs-`HBM` capacity cost-scaling theorem (`C = B * c`):
   for required model/KV capacity `B > 0` and unit costs `chbf < chbm`, proves strict total cost
   savings `B * chbf < B * chbm` AND exact savings identity `B * chbm - B * chbf = B * (chbm - chbf)`!
2. Zero-axiom `[]` `(B = 512 GB, chbf = 2 < chbm = 18 -> 1024 < 9216, saves 8192)` kernel.
-/

theorem hbf_llm_capacity_cost_savings_universal (B chbf chbm : Nat)
    (hB : 0 < B) (hcheap : chbf < chbm) :
    B * chbf < B * chbm ∧ B * chbm - B * chbf = B * (chbm - chbf) :=
  ⟨Nat.mul_lt_mul_of_pos_left hcheap hB, (Nat.mul_sub_left_distrib B chbm chbf).symm⟩

theorem hbf_llm_cost_kernel :
    (512 * 2 < 512 * 18) ∧ (512 * 18 - 512 * 2 = 512 * (18 - 2)) :=
  ⟨by decide, rfl⟩

#print axioms hbf_llm_capacity_cost_savings_universal
#print axioms hbf_llm_cost_kernel
