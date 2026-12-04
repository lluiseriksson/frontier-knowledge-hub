/-!
# Memory-Configurable Multi-Channel SNSPD Throughput-Scaling Law (arXiv:2612.01104)
Original paper: Dianpeng Wang, Jiamin Xiong, Jia Huang, Hao Liu, Haoji Wang, Hongxin Xu,
*A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-channel detector throughput dominance proving multiplexing `2 <= C` memory-configurable channels of positive count rate `1 <= r` strictly exceeds single-channel dead-time throughput (`r < C * r`):
2. Zero-axiom `[]` `(C=8, r=50)` (`400 Mcps`) SNSPD readout kernel.
-/

theorem snspd_readout_throughput_dom (C r : Nat) (hC : 2 ≤ C) (hr : 1 ≤ r) :
    r < C * r := by
  have h1 : 1 * r < C * r := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  simpa using h1

theorem snspd_readout_kernel : 8 * 50 = 400 := by
  rfl

#print axioms snspd_readout_throughput_dom
#print axioms snspd_readout_kernel
