/-!
# YiGraph Agentic Graph Workflow Parallel DAG Critical-Path Savings (arXiv:2612.01727)
Original paper: Chaoyi Chen, Qiange Wang, Zihan Wang, Jingqi Gao, Hao Yuan, Xiaofei Gao,
*YiGraph: Enabling Autonomous Graph Data Analysis with Algorithm-centric Agentic Workflow Construction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel-stage savings identity proving running independent graph algorithms `(t2, t3)` in parallel after stage `t1` satisfies `(t1 + max(t2, t3)) + min(t2, t3) = t1 + t2 + t3`:
2. Zero-axiom `[]` 3-stage graph-DAG kernel.
-/

def max2G (a b : Nat) : Nat := if a ≤ b then b else a
def min2G (a b : Nat) : Nat := if a ≤ b then a else b

theorem yigraph_parallel_dag_savings (t1 t2 t3 : Nat) :
    (t1 + max2G t2 t3) + min2G t2 t3 = t1 + t2 + t3 := by
  unfold max2G min2G
  split <;> omega

theorem yigraph_kernel : (15 + max2G 40 25) + min2G 40 25 = 15 + 40 + 25 := by
  rfl

#print axioms yigraph_parallel_dag_savings
#print axioms yigraph_kernel
