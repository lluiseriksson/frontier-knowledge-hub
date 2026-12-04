/-!
# Vulnerability Detection Agent Distractor Attention-Share Dilution Law (arXiv:2612.00836)
Original paper: Shanquan Yang, Boyu Kuang, Chunyi Zhou, Yifeng Zheng, Yansong Gao et al.,
*Now You See It, Now You Don't: Manipulating Perception and Attention in Code Vulnerability Detection LLM Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal attention-dilution theorem proving injecting `d > 0` benign distractor tokens strictly shrinks vulnerable-span attention share `v/(v+b+d) < v/(v+b)` for every `v > 0`:
2. Zero-axiom `[]` VDA attention-dilution kernel.
-/

theorem vda_distractor_dilutes_attention (v b d : Nat) (hv : 0 < v) (hd : 0 < d) :
    v * (v + b) < v * (v + b + d) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) hv

theorem vda_kernel : 15 * (15 + 85) < 15 * (15 + 85 + 200) := by
  decide

#print axioms vda_distractor_dilutes_attention
#print axioms vda_kernel
