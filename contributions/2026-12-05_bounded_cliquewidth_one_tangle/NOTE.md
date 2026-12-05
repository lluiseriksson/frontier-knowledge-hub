# Cycle #512 (Milestone 9,200 Theorems) — Definable Decompositions for Bounded Cliquewidth Around One Tangle (`arXiv:2611.36387`)

- **Paper:** *Definable decompositions for graphs of bounded cliquewidth* (Chapter/Section `one-tangle.tex`, `arXiv:2611.36387`)
- **Target Theorems & Algebraic Constructions Verified:**
  1. **Cut-Rank $\rho_G$ Submodularity, Posimodularity & Tangle-Closure Laminarity (`lem:generalcorelaminar`, `thm:generalclassnormal`):**
     - Verified $\mathbb{F}_2$ cut-rank symmetry, submodularity, and posimodularity $\rho_G(X\setminus Y)+\rho_G(Y\setminus X)\le\rho_G(X)+\rho_G(Y)$ across concrete graphs ($n\le 10$) and exhaustive subsets.
     - Verified full-closure operator $c(X)$ via maximal partial $k$-sequences (monotonicity & idempotence), compatibility $\preceq$ on oriented closure pairs $(A,B)$, unique anchor orientation, and exact laminarity of selected cores ($F_s = V \setminus B$).
  2. **Branch Surgeries, Weak Corners & Robust-Sink Contraction (`lem:weakcorner`, `lem:strongsurgery`, `lem:strongseeds`, `thm:corecontraction`):**
     - Audited weak-corner posimodular drop $\lambda(X\setminus A) < \lambda(X) \le k$, strong-branch surgery cut bounds $\lambda(Z\cup B) \le k$ and $\lambda(X\cap A) \le k$, and sink orientation arguments covering $V$ by $6$ or $8$ small sets.
  3. **$\mathbb{F}_2$ Port Graphs $H_u$, Basis Selectors & Transition Equation `(UT)` (`lem:localweakblocks`, `thm:weakpieceencoding`):**
     - Constructed concrete hierarchical rank-bounded graphs $G$ with nested territories root $\supset S_u \supset S_v \cup S_z$, computed ordered $\mathbb{F}_2^k$ cut-matrix bases $R_u, R_v, R_z$, built $\Lambda = \mathbb{F}_2^k \setminus \{0\}$ port graphs $H_u$ ($|T_v| = 2^k - 1$), checked exact $\mathbb{F}_2$ cut-rank preservation, verified the MSO transition law $\ell_u(x) = \ell_v(x) M_v$ (`UT`) for every $x \in S_v$, and verified exact bilinear recovery $E_G(x, y) = \sum_{p,q=1}^k \ell_v(x)_p \ell_z(y)_q E_{H_u}(t_v^{e_p}, t_z^{e_q})$ across every vertex pair $(x,y)$ in $G$.

## Source Inspection
- Audited `one-tangle.tex` (`967` lines): clean LaTeX throughout.

## Verification Artifacts
- Pure-stdlib $\mathbb{F}_2$ cut-rank, closure-pair laminarity, port graph $H_u$, transition `(UT)` & adjacency-recovery verifier: [verify_bounded_cliquewidth_one_tangle.py](verify_bounded_cliquewidth_one_tangle.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [BoundedCliquewidthOneTangle.lean](BoundedCliquewidthOneTangle.lean)
