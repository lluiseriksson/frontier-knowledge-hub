# Functorial Real & Complex Lorentzian Lattices from Graphs (`arXiv:2611.35602`)

- **Paper:** Tathagata Basak and Jon McCammond, *Lorentzian Lattices from Graphs* (`arXiv:2611.35602`).
- **Core Algebraic & Geometric Results:**
  1. **Functorial $(r,0,-1)$ Graph-to-Lattice Construction (`thm:latt-functor`, `thm:clatt-functor`):**
     For any real algebraic integer $r > 0$ whose ring of integers $\mathcal{O}(r)$ is a PID, passing from the formal $(r,0,-1)$ Gram matrix $rI - A$ modulo its radical to a non-degenerate quotient defines a functor from connected graphs with second eigenvalue $\lambda_2 = r$ (and connected induced $\lambda_2=r$ subgraphs) to Lorentzian $\mathcal{O}(r)$-lattices. Functoriality requires $r \neq \lambda_1$ (failing for a triangle $K_3$ with $\lambda_1=2$ inside $T(6)$ with $\lambda_2=2$, `ex:affine-fail`).
  2. **Kneser Family $KG(n,2) \to L_n \subset I_{n,1}$ (`def:kneser-lattices`, `prop:kneser-complement`):**
     For $n \ge 5$, $KG(n,2)$ is strongly regular with parameters $(\binom{n}{2}, \binom{n-2}{2}, \binom{n-4}{2}, \binom{n-3}{2})$, spectrum $\{(n-2)(n-3)/2^1,\ 1^{\binom{n}{2}-n},\ (3-n)^{n-1}\}$, and explicit roots $\alpha_{ij} = e_0 + e_i + e_j \in I_{n,1}$ realizing $L_n = \gamma^\bot \cap I_{n,1}$ for $\gamma = (2 \mid 1^n)^\tr$ with exact discriminant $\gamma^2 = n - 4$.
  3. **Projective-Plane Incidence Graphs & Complex Hyperbolic Ball Quotients (`def:p2fq`, `maincor:eisen`, `maincor:gauss`):**
     Wait-free incidence matrices $M$ of $\mathbb{P}^2_{\mathbb{F}_q}$ ($g = q^2+q+1$, $k = q+1$, $\mu = 1$, $M M^\tr = qI + J$) give $14$-vertex Heawood ($\mathbb{F}_2$, $\sqrt{2}$, Gaussian $\mathbb{Z}[i]$) and $26$-vertex bimonster ($\mathbb{F}_3$, $\sqrt{3}$, Eisenstein $\mathbb{Z}[\omega]$) bipartite graphs, lifting to complex reflection groups $\Gamma_3 \subset \Gamma_4 \subset \proj U(4,1)$ and $\Gamma_9 \subset \Gamma_{13} \subset \proj U(13,1)$.
- **Artifacts:**
  - Exact integer Gram/incidence verifier: `verify_lorentzian_lattices_from_graphs.py`
  - Zero-axiom Lean 4 formalization: `LorentzianLatticesFromGraphs.lean`
