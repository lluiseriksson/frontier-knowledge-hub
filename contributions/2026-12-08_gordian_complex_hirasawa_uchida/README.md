# 2612.11323 — The Gordian Complex Is an $\mathbb{R}^\infty$-Manifold

- **Paper:** Alexey Yu. Miller, *The Gordian complex is an $\mathbb{R}^\infty$-manifold*, `arXiv:2612.11323`
- **Core Results Formalized & Verified:**
  1. **Resolution of the Hirasawa–Uchida Problem (`th:HU`, `cor:question`, `cor:infty`)**: Every star subgraph on $n+1$ vertices in the Gordian graph $\mathcal{G}^{(1)}$ extends to an infinite clique whose vertices are adjacent to all $n+1$ vertices; hence every $n$-simplex embeds into simplices of arbitrarily high dimension and the geometric realization $|\mathcal{G}|$ is an $\mathbb{R}^\infty$-manifold.
  2. **Tomsk Lemma & Diagrammatic Star Construction (`lem:torus-meridian`, `lem:tomsk`, `lem:spec-diag`)**: Verification of incompressibility via meridian linking, Malyutin's non-splittability criterion on unknotted one-holed tori ($m_H, l_H$ linked to $K \implies \partial H$ linked to $K$), and simultaneous crossing-switch diagrams $\{c_1, \dots, c_n\}$.
  3. **Gordian Metric, Signature & Skein Invariant Verification**: Exact integer/polynomial verification of Murasugi signature bound $|\sigma(K_1) - \sigma(K_2)| \le 2 d_G(K_1, K_2)$, Conway/Alexander polynomial skein relation $\nabla(L_+) - \nabla(L_-) = z \nabla(L_0)$ under crossing changes, determinant parity $|\Delta_K(-1)| \equiv 1 \pmod 2$, and arbitrary-dimension $(2, 2k+1)$ torus-knot connected-sum cliques at pairwise Gordian distance $1$.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_gordian_complex_hirasawa_uchida.py` -> exact Conway skein polynomial arithmetic, torus-knot signatures, and infinite-clique Gordian distance bounds (`OVERALL: ALL PASS`).
  - `lean lean/GordianComplexHirasawaUchida.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
