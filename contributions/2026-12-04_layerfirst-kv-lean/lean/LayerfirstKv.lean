/-!
# Layer-First Prefix KV-Cache Loading Pipelined TTFT Overlap Dominance (arXiv:2612.05370)
Original paper: Ruozhuo Gan, Yuedong Xu,
*Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Layer-Pipelined TTFT Dominance proving that when `L >= 2` Transformer layers overlap KV-load `tLoad >= 1` with layer compute `tComp` (`tLoad <= tComp`), pipelined TTFT `tLoad + L * tComp` strictly undercuts sequential load-then-compute `L * (tComp + tLoad)`:
2. Zero-axiom `[]` `(L = 4, tComp = 5, tLoad = 3)` CloudMatrix KV-pipelining kernel.
-/

theorem layerfirst_kv (L tComp tLoad : Nat)
    (hL : 2 ≤ L) (hLd : 1 ≤ tLoad) :
    tLoad + L * tComp < L * (tComp + tLoad) := by
  have hDist : L * (tComp + tLoad) = L * tComp + L * tLoad := Nat.mul_add L tComp tLoad
  have hOne : 1 * tLoad < L * tLoad := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at hOne
  omega

theorem layerfirst_kv_kernel : 3 + 4 * 5 < 4 * (5 + 3) := by
  decide

#print axioms layerfirst_kv
#print axioms layerfirst_kv_kernel
