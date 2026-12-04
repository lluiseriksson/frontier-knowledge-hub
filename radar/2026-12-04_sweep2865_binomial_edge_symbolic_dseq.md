# Sweep #2865 — Symbolic Powers of Binomial Edge Ideals: Combinatorial Proof of Cor. 6.7 & Minimal $n=8$ Net-Free Counterexample (`arXiv:2612.04627`)

- **Date:** 2026-12-04
- **Paper:** Marie Amalore Nambi & S. Selvaraja, *Symbolic powers of binomial edge ideals via $d$-sequences*, `arXiv:2612.04627` (`math.AC`)
- **Contribution:** [#2790 — `contributions/2026-12-04_binomial_edge_symbolic_dseq/NOTE.md`](../contributions/2026-12-04_binomial_edge_symbolic_dseq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2888` | **Lemma ID:** `LEM-2026-12-04-333315621`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`742 ms`, SHA-256 `8f8a31af41c3c7c28a3b9fac9fbfac3aa5e6b8e78a59ac02546513646453c063`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Advances
1. **NEW Direct Combinatorial Proof & Generalization of Corollary 6.7 (solving open problem at line 1936):** Proves directly from HHHKR closed labellings that closed graphs are claw-free and net-free, and that in **every claw-free, net-free graph $G$**, every connected component of any contact graph $H_W$ touches $\le 2$ anchor components of $G - W$, giving a canonical $2$-coloring ($H_W$ bipartite!). Verified on all `193` connected closed graphs ($n = 4..7$, `8,939` anchored pairs) + `84` non-chordal claw-free net-free pairs + sharpness witnesses $H_W = C_4, P_4$.
2. **NEW Vertex-Minimal $n = 8$ Net-Free Counterexample $G_8$ & Chromatic Anchor Family $G_{2k+4}$:** Proves $|V(G)| \ge (2k+1) + \chi(C_{2k+1}) = 2k+4 \ge 8$ for any net-free graph with non-bipartite contact graph, and constructs triangle-free $G_{2k+4}$ ($8$ vertices, $16$ minimal primes at $k=2$ vs $10$ vertices, $21$ minimal primes for $C_5^*$) achieving $J_{G_8}^{(2)} = J_{G_8}^2$ (via [ERT] $n \le 8$) yet $J_{G_8}^{(s)} \ne J_{G_8}^s$ for all $s \ge 3$ and $\rho(J_{G_8}) \ge 6/5$.
