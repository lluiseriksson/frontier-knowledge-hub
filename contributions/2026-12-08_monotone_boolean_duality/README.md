# Cycle #2001 — Monotone Boolean Duality Testing & Hypergraph Transversals (`arXiv:2612.11633`)

- **Paper:** Khaled Elbassioni, Rishikesh Gajjala, Saurabh Ray, *Monotone Boolean Duality Testing in $N^{O(\sqrt{\log N/\log\log N})}$ Time*, [`arXiv:2612.11633`](https://arxiv.org/abs/2612.11633) (`cs.CC`).
- **Verification scripts:**
  - Zero-float exact Boolean/combinatorial verifier: [`verify_monotone_boolean_duality.py`](./verify_monotone_boolean_duality.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/MonotoneBooleanDuality.lean`](./lean/MonotoneBooleanDuality.lean)

## Verified Core Results
1. **CNF–DNF Dualization Equivalence (`eq:functions`, `eq:D`, `eq:equivalences`):** For reduced clutter hypergraphs $\mathcal{H}, \mathcal{L}$ on ground universe $V$, $F_{\mathcal{H}}(x) = \bigwedge_{E\in\mathcal{H}}\bigvee_{u\in E} x_u$ and $D_{\mathcal{L}}(x) = \bigvee_{T\in\mathcal{L}}\bigwedge_{u\in T} x_u$ agree globally iff $\mathcal{L} = \operatorname{Tr}(\mathcal{H})$ (minimal hitting sets of $\mathcal{H}$), verified explicitly on $K_3, C_4, K_4$, Fano-plane $PG(2,2)$ lines, and counterexamples $\mathcal{L}\ne \operatorname{Tr}(\mathcal{H})$.
2. **Input Encoding Size & Predictor Universe Envelope (`eq:size`, `lem:predictor-size`):** $N = 2 + |U_0| + \sum_{E\in\mathcal{H}}(1 + |E|) + \sum_{T\in\mathcal{L}}(1 + |T|)$ enforces $R \le \sum |E| + \sum |T| \le N - 2$ and $|\mathcal{H}| + |\mathcal{L}| \le \tfrac{1}{2}(N - 2)$ after preprocessing.
