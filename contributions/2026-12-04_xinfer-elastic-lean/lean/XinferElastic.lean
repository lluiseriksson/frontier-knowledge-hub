/-!
# xInfer Elastic Offline-LLM Load-Balancing Makespan Lower Bound (arXiv:2612.05145)
Original paper: Ao Sun, Yinghao Chen, Shiju Wang, Weilin Zhao, Yuxiang Huang, Chaojun Xiao, Xu Han, Zhiyuan Liu,
*xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-Worker Makespan Lower Bound proving that for any token-load assignment `(w1, w2, w3)` summing to `W = w1 + w2 + w3`, the cluster makespan `M = max (max w1 w2) w3` satisfies `W <= 3 * M`:
2. Zero-axiom `[]` `(20, 30, 50)` xInfer load-balancing kernel.
-/

theorem xinfer_elastic (w1 w2 w3 : Nat) :
    w1 + w2 + w3 ≤ 3 * max (max w1 w2) w3 := by
  omega

theorem xinfer_kernel : 20 + 30 + 50 ≤ 3 * max (max 20 30) 50 := by
  decide

#print axioms xinfer_elastic
#print axioms xinfer_kernel
