# Cycle #487: arXiv:2610.38847 — Local Quantum Fault Tolerance Without Expansion

- **Paper:** *Local Quantum Fault Tolerance Without Expansion* (David Ponarovsky; `arXiv:2610.38847`, `quant-ph`).
- **Lean 4.36.0 (`LocalQuantumFtToric.lean`):** 20 constructive theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) formalizing:
  - Minimum 4D dimension bound (`d' ≥ 2, d - d' ≥ 2 → d ≥ 4`), dual complex symmetry (`(d, d - d')`), and `d'=2` mod-2 boundary cancellation parity (`defsweeprule.tex:31-37`).
  - Sweep-rule support strict decrease `k - 1 < k` (`defsweeprule.tex:68`), potential-wall `claim:edge_pole` non-expansion & `claim:sweepshrink` strict geometric size drop (`shrink_v2.tex:12-49`).
  - Minimal explanation invariants (`minimal_explanation_form.tex:19-243`): exact $\alpha = 40(d+1)^2, \beta = 5(d+1)$ recurrences across $r \in \{0,1,2,3\}$, unconditional strict margins $\alpha \mathcal{X}_3 > 2 d \beta$ & $d + 1 + 2d\beta \le \alpha(1 + \mathcal{X}_3)$ for all $d$, and `coro:edgefaultratio` leaf-to-edge lower bound $A + F \le 2 \alpha m$.
  - Tree-separator weighted-average dichotomy (`\tau_1 m \le \tau m_1 \lor \tau_2 m \le \tau m_2`), cyclic DFS traversal pigeonhole inequality (`claim:big_subtree`), sub-periodicity modulo-$n$ injectivity, and exact exponent factorization `2^(d+2) * 4d = 2^(d+4) * d` (`theorem.tex:109-115`).
- **Exact Zero-Float Python Verifier (`verify_local_quantum_ft_toric.py`):**
  - Built explicit cubical $(d, d', n)$-Toric chain complexes $(3,2,4)$ and $(4,2,3)$, verified $\partial^- \circ \partial^- = 0$ on ALL basis faces and CSS parity-check orthogonality $H_X H_Z^\top \equiv 0 \pmod 2$.
  - Implemented and exhaustively verified Ponarovsky's recursive `claim:findcor` higher-dimensional sweep solver on ALL rooted chains across $(3,2)$ (`8` cases), $(4,2)$ (`64` cases), and $(4,3)$ (`16` cases — proving the $d' \ge 3$ Kubica–Preskill inductive conjecture computationally), verifying both $(\partial^- \tilde{z})|_{v+} = \sigma|_{v+}$ and $\mathbf{Str}_{0+}(v, \tilde{z}) \subseteq \mathbf{Str}_{0+}(v, \sigma|_v)$.
  - Verified `claim:agreement` (`z \in \mathcal{C}_v \implies \exists w \in \text{Stab}_v, w|_v = z`) exhaustively across all local codewords of $(3,2)$, $(4,2)$, and $(4,3)$, simulated full noiseless sweep shrinking droplets to erasure in $\le \operatorname{Size}(\partial^- z_0)$ steps, and checked all exact integer/rational explanation & tree-separator constants across `d = 3..10`.
- **Caught Typos in `arXiv:2610.38847` TeX source:**
  1. `minimal_explanation_form.tex:2`: `\label{subsection:explantion}` & `:16`: `\label{def:explantation}` (misspelled `explanation`).
  2. `tree_sparator.tex`: filename misspelled `sparator` (`separator`).
  3. `reducederr.tex:83`: sentence break `"Be the cycle corresponding to $z$."` after inline math display.
