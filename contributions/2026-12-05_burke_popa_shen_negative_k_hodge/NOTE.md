# Negative Algebraic K-Theory and Mixed Hodge Theory (arXiv:2607.12672)

- **Authors:** Andrew Burke, Mihnea Popa, Wanchun Shen, *Negative $K$-Theory and Hodge Theory*, arXiv:2607.12672 (`math.AG`, `math.KT`).
- **Core Results:**
  1. **Threefold Negative $K$-Groups & $\mathbb{Q}$-Factoriality Defect (`Theorem thm:threefolds`):** For a complex projective threefold $X$:
     - If $X$ is of klt type, $K_{-3}(X) = 0$ and $K_{-2}(X) \simeq \operatorname{coker}(\bigoplus_j \operatorname{Pic} S_j \to \bigoplus_k \operatorname{Pic} C_k)$ on a strong resolution; if singularities are isolated, $K_{-1}(X)_{\mathbb{Q}} \simeq \operatorname{gr}_2^W H^3(X,\mathbb{Q})$ equals the $\mathbb{Q}$-factoriality defect quotient (`0 -> Pic(X)_Q -> Cl(X)_Q -> sum Cl(O^_{X,x})_Q -> K_{-1}(X)_Q -> 0`, holding over $\mathbb{Z}$ for lci), vanishing iff cohomology is pure iff global and summed local analytic $\mathbb{Q}$-factoriality defects coincide.
     - If $X$ has rational singularities, $K_{-3}(X)_{\mathbb{Q}} = K_{-2}(X)_{\mathbb{Q}} = 0$.
  2. **Mixed Hodge Weight / $m$-Rational Framework (`Conjecture main-KH-conjecture` & Higher Singularity Correspondence):** Connects mixed Hodge weight vanishing ($W_{j-i} H^j(X,\mathbb{Q}) = 0$ for $j \le 2n - i$) and Du Bois duality $D_m$ to rational homotopy $K$-theory vanishing $KH_{-i}(X)_{\mathbb{Q}} = 0$, $m$-Du Bois to $K_j(X) \xrightarrow{\sim} KH_j(X)$, and $m$-rationality ($m$-Du Bois $+ D_m$) to rational $K$-vanishing, strengthening Weibel's $K_{-n}(X) \simeq H^n_{\mathrm{cdh}}(X,\mathbb{Z})$ ($K_j = 0$ for $j < -n$).
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_burke_popa_shen_negative_k_hodge.py`) testing Weibel's dimension vanishing range $j < -n$, klt threefold $\mathbb{Q}$-factoriality defect exact sequence Euler characteristic $\chi = 0$, mixed Hodge weight cutoff $j \le 2n - i$ for $i > 0$, and smooth vanishing $K_{<0}(X) = 0$.
  - Axiom-free Lean 4.36.0 formalization (`BurkePopaShenNegativeKHodge.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
