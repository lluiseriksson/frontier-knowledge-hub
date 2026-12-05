# Cohomology & Local Duality of Pseudo-Reductive Groups (`arXiv:2611.34570`)

- **Paper:** Zev Rosengarten, *Cohomology of pseudo-reductive groups over local function fields* (`arXiv:2611.34570`).
- **Core Algebraic-Arithmetic & Topological Results:**
  1. **Local Duality for All Connected Linear Algebraic Groups (`thm:main`):**
     Over any local function field $K$ ($\mathrm{char}(K)=p>0$), the pairing $\mathrm{H}^1(K, G) \times \operatorname{Ext}^1(G, \mathbb{G}_m) \to \mathbb{Q}/\mathbb{Z}$ induces a topological isomorphism
     $$\mathrm{H}^1(K, G) \xrightarrow{\sim} \operatorname{Ext}^1(G, \mathbb{G}_m)^D$$
     between the discrete countable set $\mathrm{H}^1(K, G)$ and the Pontryagin dual of the compact, Hausdorff, second-countable group $\operatorname{Ext}^1(G, \mathbb{G}_m)$. The double-eval map $\operatorname{Ext}^1(G, \mathbb{G}_m) \to (\operatorname{Ext}^1(G, \mathbb{G}_m)^D)^*$ is bijective iff $\operatorname{Ext}^1(G, \mathbb{G}_m)$ is finite (`mainthmrmktop`).
  2. **Functor Topology & Finite-Index Clopen Embedding (`prop:repunits`, `prop:topext`, `lem:H^1(G^)Exttops`):**
     For $0 \to \mathrm{R}_{A/K}(\mathbb{G}_m) \to \mathrm{Units}_{X/K} \to E \to 0$, Hilbert 90 gives $\mathrm{H}^1(K, \mathrm{R}_{A/K}(\mathbb{G}_m)) \cong \mathrm{H}^1(A, \mathbb{G}_m) = 0$ and finite $(BU)(K)$. The exact sequence
     $$0 \longrightarrow \mathrm{H}^1(K, \widehat{G}) \xrightarrow{\phi} \operatorname{Ext}^1(G, \mathbb{G}_m) \xrightarrow{\psi} \operatorname{Ext}^1_{\overline{K}}(G, \mathbb{G}_m)$$
     realizes $\phi$ as a homeomorphism onto a finite-index clopen subgroup.
  3. **Baer-Sum Čech Additivity & Generalized Standard Reduction (`prop:addin2ndarg`, `lem:caseofcomltwrsc`, `mainthmdiagpf`):**
     Quotienting $E_1 \times_G E_2$ by $\Delta(\mathbb{G}_m)$ ($t \mapsto (\iota_1(t), \iota_2(t^{-1}))$) gives exact 2-cocycle additivity $d(\beta_1,\beta_2) = d\beta_1 + d\beta_2 \in \check{H}^2(K, \mathbb{G}_m)$. In characteristic $2$, basic non-reduced factors satisfy $\mathrm{R}_{F/K}(H)_{\overline{K}}^{\mathrm{red}} \simeq \mathrm{Sp}_{2n}$ with vanishing $\mathrm{H}^1$ and $\operatorname{Ext}^1$, reducing $G$ to $(C \ltimes \mathrm{R}_{K'/K}(G'))/\mathscr{C}$ where anisotropic $T' \subset G'$ forces $\widehat{\mathscr{C}}(K) = \mathrm{H}^2(K, \mathscr{C}) = 0$ and equivariant diagram chasing $g(\alpha \cdot \beta) = (h \circ f)(\alpha) + g(\beta)$.
- **Artifacts:**
  - Exact cocycle/duality verifier: `verify_pseudo_reductive_local_cohomology.py`
  - Zero-axiom Lean 4 formalization: `PseudoReductiveLocalCohomology.lean`
