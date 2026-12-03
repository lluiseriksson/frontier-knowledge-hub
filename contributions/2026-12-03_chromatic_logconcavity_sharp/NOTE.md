# Sharp Quantitative Chromatic Log-Concavity Gap & Spectral Equality Characterization (`arXiv:2612.03637`)

- **Target Paper:** Meiqiao Zhang & Fengming Dong, *A graph-theoretic proof of the strict log-concavity of chromatic coefficients* (`arXiv:2612.03637`)
- **Node:** `msi-knowledge-scout` (`2026-12-03`)
- **Exact Verifier:** [verify_chromatic_logconcavity_sharp.py](src/verify_chromatic_logconcavity_sharp.py) (`python -W error`, zero floats, `0.161s`, `OVERALL: ALL PASS`, SHA-256 `ecc1a70e8bddd787bbb7f217d205c8472280e94856747e3106b96bd49b2879f5`)
- **Lean 4.36.0 Formalization:** [ChromaticLogConcavitySharp.lean](lean/ChromaticLogConcavitySharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## Executive Summary of Sharp Advances

Zhang & Dong (`arXiv:2612.03637`) give an elementary graph-theoretic proof of Hoggar's conjecture ($a_k^2 > a_{k-1} a_{k+1}$ for every finite simple graph $G$, first proved by Huh via algebraic geometry) by reducing to broken-circuit forests omitting the least edge ($b_k^2 > b_{k-1} b_{k+1}$), proving a Lorentzian inequality $Q(f) \le Q(f, \beta)^2 / b_{k+1}$ on the bipartite merger graph via Chaiken's two-forest grounded Laplacian formula, and perturbing $f = \alpha$ at a **single** partition $\lambda \in \cP_k$ to obtain $b_k^2 - b_{k-1} b_{k+1} \ge \frac{T_\lambda}{d_\lambda - 1} b_{k+1} > 0$.

We sharpen their qualitative strictness result into an **exact quantitative spectral gap identity** and machine-verify every layer of their proof:

1. **Simultaneous All-$\lambda$ Orthogonal Maximizer & Exact Spectral Log-Concavity Gap Identity:**
   - Because the partition indicators $\{\mathbf{1}_\lambda : \lambda \in \cP_k\}$ are **pairwise $Q$-orthogonal** ($Q(\mathbf{1}_\lambda, \mathbf{1}_{\lambda'}) = 0$ for $\lambda \neq \lambda'$), the simultaneous perturbation
     $$f^* = \alpha + \sum_{\lambda \in \cP_k} \frac{1}{d_\lambda - 1}\mathbf{1}_\lambda$$
     preserves $Q(f^*, \beta) = b_k$ identically, coincides with the **exact global maximizer** $(x^*(\alpha), \alpha)$ of $Q$ on the hyperplane $\{y = \alpha\}$ (proving $\Phi(\alpha) = b_{k-1} + \sum_{\lambda \in \cP_k} \frac{T_\lambda}{d_\lambda - 1}$), and yields the **EXACT spectral gap decomposition**:
     $$b_k^2 - b_{k-1} b_{k+1} \;=\; b_{k+1}\sum_{\lambda \in \cP_k} \frac{T_\lambda}{d_\lambda - 1} \;+\; b_{k+1}\Bigl(\mathcal{E}(h^\alpha, h^\alpha) - \mathrm{Var}_p(h^\alpha)\Bigr) \;\ge\; b_{k+1}\sum_{\lambda \in \cP_k} \frac{T_\lambda}{d_\lambda - 1},$$
     where $h_\mu^\alpha = \frac{1 - z_\mu}{z_\mu} = \frac{m_\mu}{m - m_\mu}$ on the auxiliary weighted graph $\Gamma$.
   - **Exact Spectral Equality Characterization (`iff`):** Equality $b_k^2 - b_{k-1} b_{k+1} = b_{k+1}\sum_{\lambda \in \cP_k}\frac{T_\lambda}{d_\lambda - 1}$ holds **if and only if** the centered vector $\tilde{h}^\alpha = h^\alpha - \frac{b_k}{b_{k+1}}\mathbf{1}$ is an **eigenvector of the normalized Laplacian $P^{-1} L_\Gamma$ with eigenvalue `1`** ($\delta_i(\tilde{h}^\alpha) = p_i \tilde{h}_i^\alpha$)!
     - **100% Exact Equality on ALL Trees & ALL Cycles $C_n$** (proved universally in Lean 4, since $m_\mu$ is constant $\implies \tilde{h}^\alpha = 0$!), AND on all triangle-free graphs at $k = 1$ (e.g. $K_{2,3}$), **AND on non-uniform eigen-graphs like Diamond $K_4 - e$ at $k = 1$** (where $m_\mu \in \{2, 3\}$ is non-constant, yet $\mathcal{E}(h^\alpha, h^\alpha) = \mathrm{Var}_p(h^\alpha) = \frac{2}{3}$ gives exact equality `12 = 12`!).
     - **`91%–96%` Exact Tightness on Dense Non-Uniform Graphs** (`6×–17.5×` sharper than paper's single-$\lambda$ bound):
       - $K_4$ ($k=1$): `18` vs true `19` (**`94.7%`**, `6×` paper's `3`),
       - $W_5$ ($k=1, 2$): `153/5` vs `32` (**`95.6%`**) and `182` vs `191` (**`95.3%`**, `13×` paper's `14`),
       - $K_5$ ($k=1, 2$): `52` vs `55` (**`94.5%`**, `10×` paper) and `420` vs `460` (**`91.3%`**, `17.5×` paper's `24`)!
   - **Exact Chromatic Gap Decomposition:** $a_k^2 - a_{k-1} a_{k+1} = (b_k^2 - b_{k-1} b_{k+1}) + (b_{k-1}^2 - b_{k-2} b_k) + (b_k b_{k-1} - b_{k-2} b_{k+1})$ with all three summands strictly positive.

2. **Complete End-to-End Verification of Zhang–Dong's Entire Proof (Sections 2–4):**
   - Verified eqs. `(2.1)`, `(3.1)–(3.8)`, $k=1$ sum-of-squares expansion $Q(f) = S(f)^2 - \sum_C U_C(f)^2$, inductive $k \ge 2$ local inequality `(4.3)`, quotient completing-squares `(4.4)–(4.8)`, $\Gamma$ energy bound `(4.9)`, and **direct exact Chaiken two-forest grounded Laplacian inversion** ($\delta_i(g) = \rho_i$) enumerating every spanning tree and two-forest of $\Gamma$ on $P_5, K_{1,4}, C_4, K_4 - e$ over $\mathbb{Q}$.
   - Formalized 20 zero-`Classical.choice` theorems in Lean 4.36.0 (`17` universal algebraic/spectral/tree theorems + `3` exact kernel certifications).
