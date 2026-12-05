# Affine Post-Group Schemes, Co-Post-Hopf Algebras & Post-Lie Differentiation (`arXiv:2611.38019`)

- **Paper:** Jiefeng Liu, Jiayao Ma (Northeast Normal University), and Lực Ta (University of Pittsburgh), *Affine post-group schemes and post-Lie algebras* (`arXiv:2611.38019`).
- **Core Results Formalized:**
  1. **Categorical Post-Group Objects & Dual Co-Post-Hopf Algebras (`Def postgroup object`, `Thm affine post-group equivalent to co-post Hopf`, `Thm AffPGrp simeq CoHopf opp`):**
     Formulates post-group objects $(G, m, e, \operatorname{inv}, \rhd)$ via finite-product commutativity of distributivity $a \rhd (b \cdot c) = (a \rhd b)\cdot (a \rhd c)$, bijectivity of $L^\rhd_a$, and weighted associativity $(a \cdot (a \rhd b)) \rhd c = a \rhd (b \rhd c)$. Establishes the contravariant equivalence $\mathsf{AffPGrp}_k \simeq \mathsf{CoPHopf}_k^{\mathrm{opp}}$ sending $\mathcal{O}(G,m,\rhd)$ to a commutative co-post-Hopf algebra $(H,\mu,\eta,\Delta,\varepsilon,S,\blacktriangleright)$ with sub-adjacent Hopf coproduct $\Delta_{\blacktriangleright}(h) = h_1 h_{2,1_\blacktriangleright} \otimes h_{2,2_\blacktriangleright}$ (`Prop sub adjacent Hopf algebra`) and skew-brace isomorphism $\mathsf{AffPGrp}_k \simeq \mathsf{AffSBr}_k$.
  2. **Functorial Differentiation to Post-Lie & Rota–Baxter Lie Algebras (`Thm the post-Lie alg of affine post-group`, `Prop subjacent Lie alg and subjacent affine group`):**
     Differentiating at the identity via $\varepsilon$-derivations $\mathfrak{g} = \operatorname{Der}_{k,\varepsilon}(H,k)$ equips $\mathfrak{g}$ with post-Lie multiplication $d_1 \triangleright d_2 = \mu_k \circ (d_1 \otimes d_2) \circ \blacktriangleright$, yielding a covariant functor $\mathcal{PL}: \mathsf{AffPGrp}_k \to \mathsf{PLie}_k$ whose sub-adjacent Lie algebra $\mathfrak{g}_\triangleright$ agrees functorially with $\operatorname{Lie}(G, m^\rhd)$.
  3. **Non-Reduced Frobenius-Kernel Witness on $\alpha_p \times \alpha_p$ (`ex non-reduced example`):**
     On $\mathcal{O}(\alpha_p \times \alpha_p) = k[X,Y]/(X^p, Y^p)$ in characteristic $p > 0$, defining $(a,b) \rhd_R (c,d) = (c, d+ac)$ over $R$-points $G(R)=\{(a,b)\in R^2 : a^p = b^p = 0\}$ yields a genuine non-trivial affine pre-group scheme and sub-adjacent group law $(a,b) \boxplus^\rhd (c,d) = (a+c, b+d+ac)$ invisible to reduced $k$-points $G(k)=\{(0,0)\}$.
- **Artifacts:**
  - Exact nilpotent/co-post-Hopf & skew-brace verifier: `verify_affine_post_group_schemes.py`
  - Zero-axiom Lean 4 formalization: `AffinePostGroupSchemes.lean`
