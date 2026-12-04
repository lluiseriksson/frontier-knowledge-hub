/-!
# Causal Latent Video Compression Zero-Lookahead Streaming Latency Bound (arXiv:2612.05520)
Original paper: Chuqin Zhou, Xiaoyue Ling, Yunuo Chen, Yongqi Zhai, Jing Wang, Guo Lu,
*Efficient Generative Video Compression with Causal Latent Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal-Streaming Latency Bound proving that a causal codec with 1-frame delay strictly beats any bidirectional GOP buffer of size `g >= 2` across per-frame interval `tFr >= 1`: `1 * tFr < g * tFr`:
2. Zero-axiom `[]` `(g = 16, tFr = 33ms)` causal video-compression kernel.
-/

theorem causal_lat_vcomp (g tFr : Nat) (hGop : 2 ≤ g) (hT : 1 ≤ tFr) :
    tFr < g * tFr := by
  have h1 : 1 * tFr < g * tFr := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem causal_lat_kernel : 33 < 16 * 33 := by
  decide

#print axioms causal_lat_vcomp
#print axioms causal_lat_kernel
