/-!
# `EchoChat` Ultra-Low-Latency KWS Audio SoC: Streaming Frame-Stride Latency Law (arXiv:2612.01391)
Original paper: Huihong Liang, Longtao Huang, Zhiyi Zeng, Youquan Wang, Dongxuan Jia, and Shida Zhong,
*EchoChat: An Intelligent Audio SoC Featuring an Ultra-Low Latency, Low-Power Keyword Spotting Accelerator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal streaming KWS latency-reduction theorem (`L(S) = W + (K - 1) * S`, `K ≥ 2`, `S1 < S2`):
   proves strict latency improvement `W + (K - 1) * S1 < W + (K - 1) * S2` AND exact saved latency
   `(W + (K - 1) * S2) - (W + (K - 1) * S1) = (K - 1) * (S2 - S1)`!
2. Zero-axiom `[]` `(W = 32 ms, K = 10 frames: S = 8 ms -> 104 ms < 176 ms at S = 16 ms)` kernel.
-/

theorem echochat_kws_stride_latency_universal (W K S1 S2 : Nat)
    (hK : 2 ≤ K) (hS : S1 < S2) :
    W + (K - 1) * S1 < W + (K - 1) * S2 ∧
    (W + (K - 1) * S2) - (W + (K - 1) * S1) = (K - 1) * (S2 - S1) := by
  have hmul : (K - 1) * S1 < (K - 1) * S2 := Nat.mul_lt_mul_of_pos_left hS (by omega)
  have hsub : (K - 1) * S2 - (K - 1) * S1 = (K - 1) * (S2 - S1) :=
    (Nat.mul_sub_left_distrib (K - 1) S2 S1).symm
  exact ⟨by omega, by omega⟩

theorem echochat_kws_lat_kernel :
    (32 + (10 - 1) * 8 = 104) ∧ (32 + (10 - 1) * 16 = 176) ∧ (104 < 176) :=
  ⟨rfl, rfl, by decide⟩

#print axioms echochat_kws_stride_latency_universal
#print axioms echochat_kws_lat_kernel
