# arXiv:2612.06420 (`cs.DS`) — After ETH: Directed Hamiltonicity in Subexponential Time

- **Title:** After ETH: Directed Hamiltonicity in Subexponential Time
- **Authors:** Ajaykrishnan E S (UCSB), Daniel Lokshtanov (UCSB), Saket Saurabh (IMSc / Univ. Bergen), Jie Xue (NYU Shanghai)
- **arXiv ID:** `2612.06420`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Subexponential Directed & Undirected Hamiltonicity (`cor:algorithm`):** For every fixed $\delta \in (0, 1/2)$, there is a one-sided-error randomized algorithm solving Directed and Undirected Hamiltonian Cycle and Path on $n$-vertex graphs in time $2^{O_\delta(n/\log^{1/2-\delta} n)}$, breaking the dense $2^{O(n)}$-type barrier without any degree assumption.
2. **Deterministic Sparsification Without Compression (`thm:sparse`):** For any integer $1 \le r \le n$ and $d = 36\lceil n/r\rceil^2$, a deterministic algorithm in $n^{O(r)} \ell^{O(1)}$ time outputs $n^{O(r)}$ spanning subgraphs $H$ with $\Delta^+(H) \le d$ such that at least one $H$ preserves a minimum-cost Hamiltonian cycle whenever $G$ is Hamiltonian. Setting $s = \lceil \log_2(2n)\rceil$ and $r = \lceil n/(s+2)^2\rceil$ gives $\Delta^+(H) \le 36(s+2)^4$ and $2^{O(n/\log n)}$ graphs.
3. **Bounded-Width CNF Mod-$p$ Isolation & Graph Reductions (`thm:subgraph`, `thm:reduction`):** Given $\Delta^+(H) \le C \log^c n$ and $\varepsilon \in (0,1]$, each sparse subgraph maps in polynomial time to $(\varphi, p)$ with prime $p = O(\log n)$, CNF width at most $2\lceil (c+2)/\varepsilon\rceil$ ($2\lceil 6/\varepsilon\rceil$ at $c=4$), and $O(n \log^\varepsilon n/\varepsilon)$ variables such that $p \mid \mathrm{sat}(\varphi)$ on non-Hamiltonian inputs and $p \nmid \mathrm{sat}(\varphi)$ with probability $\ge (1-1/p)^n$ otherwise. Standard reductions require $n \ge 3$ for undirected-to-directed orientation and add $1$ universal hub vertex ($n+1$ total) for Hamiltonian Path.

## Verification Artifacts
- Exact Python verifier: `verify_directed_hamiltonicity_subexponential.py` (pure stdlib `Fraction` / integer checks for sparsification degree cap $36\lceil n/r\rceil^2$, $\lceil n/r\rceil \le (s+2)^2$ algebra, CNF width bound $2\lceil(c+2)/\varepsilon\rceil$, isolation survival probability $(1-1/p)^n$, concrete $n=3,4$ undirected-to-directed Hamiltonian cycle preservation + $n=2$ failure guard, and $4\to 5$-vertex universal-hub Path-to-Cycle reduction).
- Formal Lean 4.36.0 module: `lean/DirectedHamiltonicitySubexp.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
