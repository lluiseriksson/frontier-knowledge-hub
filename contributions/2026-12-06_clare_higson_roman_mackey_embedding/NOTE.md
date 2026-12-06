# Mackey Embedding for Reduced $C^*$-Algebras of Real Reductive Groups (`arXiv:2508.02504`, Cycle #1073)

- **Paper:** *A Mackey embedding for reduced C*-algebras of real reductive groups*, Pierre Clare, Nigel Higson, and Angel Román (`arXiv:2508.02504`).
- **Core Results:**
  1. **Isometric Mackey Embedding (Def. & Thm.):** For any real reductive group $G$ with maximal compact $K$ and Cartan motion group $G_0 = K \ltimes (\mathfrak{g}/\mathfrak{k})$, rescaling automorphisms $\alpha_t \in \mathrm{Aut}(C^*_r(G))$ constructed via Knapp–Stein $R$-group theory yield the isometric $C^*$-embedding
     $$\alpha(\xi_0) = \lim_{t \to 0} \alpha_t(\lambda_t(\xi_t)) : C^*_r(G_0) \longrightarrow C^*_r(G).$$
  2. **Mapping Cone Field:** The deformation-to-the-normal-cone field $\{C^*_r(G_t)\}_{t\in\mathbb{R}}$ with Haar measures $dg_t = |t|^{-\dim(G/K)} dg$ is isomorphic to $\mathrm{Cone}(\alpha)$.
  3. **Connes–Kasparov & Afgoustidis Bijection:** $\alpha_* : K_*(C^*_r(G_0)) \to K_*(C^*_r(G))$ coincides identically with the Connes–Kasparov assembly map $\mathrm{CK}$, and Afgoustidis' Mackey bijection is the unique bijection characterized by pulling back $\pi$ along $\alpha$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_clare_higson_roman_mackey_embedding.py`) + 20-theorem constructive Lean 4.36.0 proof (`ClareHigsonRomanMackeyEmbedding.lean`, `0 Classical.choice`, `0 sorry`).
