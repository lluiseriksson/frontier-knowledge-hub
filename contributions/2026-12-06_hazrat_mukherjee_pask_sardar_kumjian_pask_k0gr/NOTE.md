# Graded $K$-Theory and Groupoid Homology of Kumjian–Pask Algebras (`arXiv:2507.19879`, Cycle #1076)

- **Paper:** *Higher-rank graphs and the graded K-theory of Kumjian–Pask Algebras*, Roozbeh Hazrat, Promit Mukherjee, David Pask, and Sujit Kumar Sardar (`arXiv:2507.19879`).
- **Core Results:**
  1. **Graded Homology = Graded $K$-Theory (Thm. 3):** For any row-finite $k$-graph $\Lambda$ without sources, there is an order-preserving $\mathbb{Z}[\mathbb{Z}^k]$-module isomorphism $H_0^{\mathrm{gr}}(\mathcal{G}_\Lambda) \cong K_0^{\mathrm{gr}}(\mathrm{KP}_{\mathsf{F}}(\Lambda))$ respecting talented monoids, extending Matui's $1$-graph theorem to skew-product $k$-graph groupoids.
  2. **In-Splitting & Sink Deletion Invariance (Thms. 1–2):** Both $k$-graph moves preserve $K_0^{\mathrm{gr}}$ and induce graded Morita equivalence of Kumjian–Pask algebras.
  3. **Higher-Rank Bridging Bimodules (Lifting Thm.):** Any coherent bridging matrix $R \in \mathbb{M}_{\Lambda^0 \times \Omega^0}(\mathbb{N})$ satisfying $A_{\mathbf{e}_i} R = R B_{\mathbf{e}_i}$ ($\forall i$) yields a bridging bimodule $M(R)$ lifting $\mathfrak{h} : K_0^{\mathrm{gr}}(\mathrm{KP}(\Lambda)) \to K_0^{\mathrm{gr}}(\mathrm{KP}(\Omega))$ to a unital graded homomorphism.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_hazrat_mukherjee_pask_sardar_kumjian_pask_k0gr.py`) + 20-theorem constructive Lean 4.36.0 proof (`HazratMukherjeePaskSardarKumjianPaskK0gr.lean`, `0 Classical.choice`, `0 sorry`).
