# Cycle #506 — Superstable Graphs of Every $U$-Rank (`arXiv:2611.41133`)

- **Paper:** *Superstable graphs of every U-rank* (`arXiv:2611.41133`)
- **Author:** Marco Gioiello
- **Target Definitions, Lemmas & Constructions Verified:**
  1. **Corals $(C, f)$ and Growth Schemes $(G, g)$ (`defcor`, `trecor`, `defgro`, `kbgs`, `corsf`):**
     - Finite-height downward branching graphs satisfying acyclicity ($f^n(x) = x \implies n = 0$), connectedness ($f^n(x) = f^m(y)$), and uniform leaf depth ($f^{-1}[x] = f^{-1}[y] = \emptyset \land f^n(x) = f^m(y) \implies n = m$).
     - Proof of relative depth well-definedness (`kbgs`, lines 275–284) and partial-order antisymmetry on $T = \bigcup_{i \le n} f^{-i}[\{y\}]$ (`trecor`).
     - Superflatness (`corsf`): every coral omits $K_3^m$ for all $m < \omega$.
  2. **Stacked Ordinal Graphs $C_\alpha$ & Superflatness Bound (`ca`, `lemma0`):**
     - Injective depth-subdivision lengths $\xi_\alpha : \{0\} \cup \mathrm{limit}(\alpha) \to \omega$ ($\xi_\alpha(0) = 0$) ensure every finite set $Y$ pairwise connected by disjoint paths of length $\le m + 2$ satisfies $|Y| < m + 3$.
     - Exact order-isomorphism $g : X_{\alpha, k} \to W$ between eventually constant $\alpha$-sequences and finite non-stuttering pairs $(\rho_1, \rho_2)$ (`satth`, lines 807–815).
  3. **Symmetric Edge Subdivision $G^{(n)}$ & Non-$\omega$-Stable Coding (`Gn`, `nos`):**
     - Path-subdivision vertices $x_i^{(a,b)} = x_{n-1-i}^{(b,a)}$ define a clean involution preserving undirected symmetry and algebraic closure $(acl(C))^{(n)} = acl^{(n)}(C)$.
     - Graphs $\mathbb{Z}_X$ attached to an undirected $\mathbb{Z}$-chain satisfy $\mathbb{Z}_X \cong \mathbb{Z}_{X'}$ iff $X'$ is a translation of $X$, yielding $2^{\aleph_0}$ non-isomorphic countable substructures (`nos`).

## Source Typos Identified in `Superstable_graphs_of_every_U-rank.tex`
- **Line 143:** `a R^* b'` has a stray prime on `b'` (should be `a R^* b`).
- **Line 343:** `\alpha < \lambda_1` in the `c_\alpha^0` clause where $c_\alpha^n$ is indexed by `\alpha < \lambda_2`.
- **Line 344:** `y = c_\alpha^n \text{ and } y = c_\alpha^{n+1}` duplicates `y =` where the source vertex should be `x = c_\alpha^{n+1}`.
- **Lines 796 & 798:** Unmatched opening parenthesis `\xi_\alpha(d(b)` appears without its closing `)`.

## Verification Artifacts
- Pure-stdlib finite coral, $C_\alpha$-superflatness, $X_{\alpha,k} \leftrightarrow W$ bijection, and $\mathbb{Z}_X$ shift-orbit verifier: [verify_superstable_graphs_u_rank.py](verify_superstable_graphs_u_rank.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [SuperstableGraphsURank.lean](SuperstableGraphsURank.lean)
