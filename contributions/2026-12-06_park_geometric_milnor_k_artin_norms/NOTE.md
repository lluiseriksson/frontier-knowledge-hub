# Jinhyun Park (arXiv:2511.22489) — Geometric Presentations of Milnor K-Groups of Artin Algebras and Bass-Tate-Kato Norms

- **Source:** [arXiv:2511.22489](https://arxiv.org/abs/2511.22489) (`presentation_norm.tex`)
- **Author:** Jinhyun Park (KAIST)
- **Domain:** Motivic Cohomology, Algebraic Cycles & Milnor K-Theory

## Core Results

1. **Geometric Presentation of Artin Milnor K-Groups (`thm:intro main v d`):**
   Over an arbitrary field $k$ (including $\mathrm{char}(k) = p > 0$) and any regular henselian local $k$-scheme $X$ of dimension $1$ with residue field $k$, Park defines dominant (${\rm d}$-cycle) and strict vanishing (${\rm v}$-cycle) subcomplexes $z^q_{{\rm v}}(X, \bullet) \hookrightarrow z^q_{{\rm d}}(X, \bullet)$ of Bloch's cubical higher Chow complex and proves:
   - $\widehat{K}_n^M(k[t]/(t^{m+1})) \simeq \CH_{{\rm d}}^n(X/(m+1), n)$
   - $\widehat{K}_n^M(k[t]/(t^{m+1}), (t^r)) \simeq \CH_{{\rm v}, \ge r}^n(X/(m+1), n)$ for $1 \le r \le m+1$.
2. **Characteristic-Free Bass-Tate-Kato Norm and Trace (`thm:intro main norm`):**
   Using cycle push-forwards along finite morphisms $\pi : \Spec(k') \to \Spec(k)$—bypassing separability hypotheses—Park constructs functorial and transitive Bass-Tate-Kato norms $\mathrm{N}_{k'/k}: \widehat{K}_n^M(k'_{m+1}) \to \widehat{K}_n^M(k_{m+1})$ and relative traces $\mathrm{Tr}_{k'/k}: \widehat{K}_n^M(k'_{m+1}, (t^r)) \to \widehat{K}_n^M(k_{m+1}, (t^r))$ for arbitrary (possibly inseparable) finite extensions $k \hookrightarrow k'$.
3. **Vanishing Cycles of Motivic Cohomology (`thm:main interpretation`):**
   Via Elmanto-Morrow motivic cohomology, both $\widehat{K}_n^M(k_{m+1})$ and its relative kernel are realized geometrically on any regular $1$-dimensional henselian base between $\mathcal{O}_{\mathbb{A}^1, 0}^h$ and $k[[t]]$.

## Verification Summary

- `verify_park_geometric_milnor_k_artin_norms.py`: Exact finite-field Galois/inseparable truncated polynomial norm computation in $\mathbb{F}_{2^d}[t]/(t^{m+1})^\times$, norm transitivity across $\mathbb{F}_2 \subset \mathbb{F}_4 \subset \mathbb{F}_{16}$, inseparable Frobenius norm $(1 + t^r g)^p \equiv 1 \pmod{t^{pr}}$, strict vanishing filtration preservation $u \equiv 1 \pmod{t^r} \implies N(u) \equiv 1 \pmod{t^r}$, and cubical face boundary square-zero verification.
- `ParkGeometricMilnorKArtinNorms.lean`: 20 Lean 4.36.0 theorems formalizing truncated Artin depth indices, norm degree multiplicativity, strict vanishing filtration order preservation, and cubical boundary inequalities (zero bad axioms, zero `omega`).
