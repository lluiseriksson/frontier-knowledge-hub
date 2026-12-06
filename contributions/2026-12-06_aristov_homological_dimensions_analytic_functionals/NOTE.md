# O. Yu. Aristov (arXiv:2510.26249) — Homological Dimensions of Algebras of Analytic Functionals

- **Source:** [arXiv:2510.26249](https://arxiv.org/abs/2510.26249) (`Aristov_hom_dim_ENG.tex`)
- **Author:** O. Yu. Aristov (Harbin Institute of Technology)
- **Domain:** Topological Homology, Lie Groups & Analytic Functional Algebras

## Core Results

1. **Invariant Homological Dimensions Controlled by Solvable Radical (`homdimth`, Corollaries `hdAM`, `hdPIE`):**
   By Hochschild's theorem, the linearization $G/\Lambda$ of a connected complex Lie group $G$ splits as a semidirect product $B \rtimes L$, where $B$ is simply connected solvable and $L$ is linearly complex reductive. Aristov computes the global projective dimension ($\mathrm{dg}$), bidimension ($\mathrm{db}$), and weak counterparts ($\mathrm{w.dg}$, $\mathrm{w.db}$) of the algebra of analytic functionals $\mathscr{A}(G)$—as well as its Arens–Michael envelope $\widehat{\mathscr{A}}(G)$, PI-envelope $\widehat{\mathscr{A}}(G)^{\mathrm{PI}}$, and intermediate exponentially weighted completions $\mathscr{A}_{\omega_{\max}^\infty}(G/\Lambda)$—showing they ALL coincide with $\dim_{\mathbb{C}} B$!
2. **Relative Homological Triviality Over $\mathscr{A}(B)$ via Analytic Smash Products (`beAHcom`, `C4mainexdi`):**
   Realizes $\mathscr{A}(B \rtimes L)$ as an analytic smash product $\mathscr{A}(B) \mathop{\widehat{\#}} \mathscr{A}(L)$ of $\widehat{\otimes}$-Hopf algebras, lifting the bar resolution $\beta_\bullet(A, \mathbb{C})$ into $(A \mathop{\widehat{\#}} H)$-modules and showing $\mathscr{A}(G/\Lambda)$ is relatively homologically trivial over $\mathscr{A}(B)$ while weighted completions give homological epimorphisms.

## Verification Summary

- `verify_aristov_homological_dimensions_analytic_functionals.py`: Exact rational (`Fraction`) bar-resolution & Lie cohomology checks: constructs the exact non-normalized augmented bar complex differentials $d_n : A^{\otimes (n+2)} \to A^{\otimes (n+1)}$ (`d_n(a_0 \otimes \dots \otimes a_{n+1}) = \sum (-1)^k \dots + (-1)^{n+1} \dots \varepsilon(a_{n+1})`) from equation `(barA)` on augmented solvable upper-triangular algebra $T_2(\mathbb{Q})$ and finite group/monoid algebras, verifying $d_1 \circ d_2 == 0$ identically; plus Levi decomposition dimension invariance $\dim(B \rtimes L) = \dim B + \dim L \implies \mathrm{dg}(\mathscr{A}(B \rtimes L)) = \dim B$ independent of $\dim L$.
- `AristovHomologicalDimensionsAnalyticFunctionals.lean`: 20 Lean 4.36.0 theorems formalizing Levi semidirect dimension decomposition, reductive independence $\dim B \le \dim B + \dim L$, bar resolution degree shifts, and projective vs weak flat dimension bounds (zero bad axioms, zero `omega`).
