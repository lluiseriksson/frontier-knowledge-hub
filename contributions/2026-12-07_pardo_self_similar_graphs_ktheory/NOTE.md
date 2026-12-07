# Self-Similar Graphs, Generalizations, and Associated Algebras (arXiv:2509.18702)

- **Author:** Enrique Pardo (`math.OA`, MSC `46L05, 46L80, 16S88, 20M18`)
- **Pure-stdlib zero-float verifier:** [verify_pardo_self_similar_graphs_ktheory.py](verify_pardo_self_similar_graphs_ktheory.py) — `3694/3694` exact checks pass (`CERT_SHA256=5b53e3f52430943d11071d282c097d73c1c00794838259890f53f901879a5cb1`).
  - Verifies 1-cocycle law $(hg)|_e = h|_{g(e)} g|_e$, transfer endomorphism $\Phi_1: G^{\mathrm{ab}} \to G^{\mathrm{ab}}$, Proposition 2.6 `(T1)` relation associativity, and $H_0 \cong \mathbb{Z}/(|E|-1)\mathbb{Z}$ for binary/ternary/$5$-letter odometers.
  - Implements exact integer Smith Normal Form (`snf_exact`) to compute Corollary `c:Katsura` homology ($H_0, H_1, H_2$) and $K$-theory ($K_0, K_1$) for Cuntz $\mathcal{O}_n$, Katsura $\mathcal{O}_{\mathbb{Z},n}$, source-singular $3\times 3$ graphs ($J' \neq \emptyset$ index relation), and $2\times 2$ torsion pairs (`Z/2 + Z`, `Z/2 x Z/4`) with zero Euler characteristic check.
- **Lean 4.36.0 kernel:** [PardoSelfSimilarGraphsKtheory.lean](lean/PardoSelfSimilarGraphsKtheory.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
