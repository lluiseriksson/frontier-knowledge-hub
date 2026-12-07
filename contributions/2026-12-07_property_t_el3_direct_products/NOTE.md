# Cycle #1401 — Property (T) Groups With Arbitrarily Long Direct Product Decompositions

- **Source:** [arXiv:2612.06551](https://arxiv.org/abs/2612.06551) (`math.GR` / `math.OA`)
- **Authors:** Ionut Chifan, Daniel Drimbe, Adrian Ioana
- **Scope:** Exact finite algebraic verification over $\mathbb{F}_2$ matrix rings and $\mathrm{EL}_3(S)$ of Lemma `lem:ELproduct`, Proposition `prop:ring-square`, and Proposition `prop:square`: orthogonal idempotents $d_1 = x_1 y_1, d_2 = x_2 y_2$ ($d_1 + d_2 = 1$, $d_1 d_2 = 0$), exact unital ring embedding $\eta: A \times A \hookrightarrow A$ ($\eta(a,b) = x_1 a y_1 + x_2 b y_2$) inducing commuting monomorphisms $\theta_i(g) = (1 - d_i) I_3 + x_i g y_i$ and arbitrarily long recursive embeddings $\Theta_m: \mathrm{EL}_3(A)^{2^m} \hookrightarrow \mathrm{EL}_3(A)$, plus Steinberg elementary matrix relations $[e_{ij}(a), e_{jk}(b)] = e_{ik}(ab)$ over $\mathbb{F}_2$ and $\mathbb{F}_2[t]/(t^3)$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact matrix/ring): [`verify_property_t_el3_direct_products.py`](verify_property_t_el3_direct_products.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PropertyTEl3DirectProducts.lean`](lean/PropertyTEl3DirectProducts.lean)
