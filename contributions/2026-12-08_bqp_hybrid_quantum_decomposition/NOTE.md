# Cycle #1454 — Decomposition for Binary Quadratic Problems: Combining Exact and Quantum Methods

- **Source:** [arXiv:2612.07700](https://arxiv.org/abs/2612.07700) (`quant-ph` / `cs.DS`, `main.tex`)
- **Authors:** Baptiste Deshayes, Silvia Di Gregorio, Lucas Létocart (LIPN, Université Sorbonne Paris Nord)
- **Domain:** Combinatorial Optimization / Hybrid Quantum-Classical Matrix Generation & Max-Cut Decomposition

## Core Exact Theorems Verified
1. **Binary Cut Equivalence:** On binary assignments $x_i, x_j \in \{0, 1\}$, the QUBO Max-Cut term satisfies the exact identity
   $$x_i + x_j - 2 x_i x_j = (x_i - x_j)^2 \in \{0, 1\},$$
   equaling $1$ iff $x_i \neq x_j$ and $0$ iff $x_i = x_j$.
2. **QBI Continuous Relaxation Equivalence (Proposition 1):** Under an edge cover $E = \bigsqcup_{k=1}^K E_k$ with overlap set $\mathcal{O} = \{i \in V : |\{k : i \in V_k\}| \ge 2\}$ and consistency constraints $x_i^k = z_i$ ($\forall k,\, i \in \mathcal{O} \cap V_k$), every non-overlapping vertex $i \notin \mathcal{O}$ belongs to a unique subgraph, yielding exact objective and feasible-region equivalence between the QBI relaxation and the global Max-Cut QUBO relaxation on $[0, 1]^{|V|}$.
3. **Edge-Completion Vertex Overhead Accounting:** Expanding KaHIP balanced partitions by adding uncovered edge endpoints up to capacity $C_{\max}$ (spawning new subgraphs otherwise) satisfies $|V_k| \le C_{\max}$, $K \cdot C_{\max} \ge |V|$, and $\sum_{k=1}^K |V_k| = |V| + \sum_{i \in \mathcal{O}} (\operatorname{mult}(i) - 1)$.
4. **McCormick Continuous Linearization Bounds:** On scaled rational domain $0 \le x_i, x_j \le M$, the exact product $y_{ij} = x_i x_j$ satisfies $0 \le y_{ij} \le M x_i$, $y_{ij} \le M x_j$, $M(x_i + x_j) \le M^2 + y_{ij}$, and $0 \le M(x_i + x_j) - 2 x_i x_j \le M^2$.
5. **Hybrid Matrix Generation Exactness Invariant:** Quantum pricing (QA/QAOA) runs first; only when it fails to return a positive reduced-cost matrix does the classical exact solver verify either a new improving column or optimality certification (`total_pricing = quantum_success + classical_calls`).
