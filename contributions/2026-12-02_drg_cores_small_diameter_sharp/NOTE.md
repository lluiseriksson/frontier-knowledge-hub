# Exact Classification & Finiteness of $w_1 = w_3$ Antipodal Diameter-3 DRGs, Core Upgrade of $L(\mathrm{Pet})$, Self-Contained 1-Line Linear $K_3$-Retraction of the 729-Vertex Golay Graph & First-Principles Doob/Shrikhande Verification for `arXiv:2611.39247`

**Target paper:** Hong-Jun Ge, Kolja Knauer & Jack H. Koolen, *"Cores and endomorphisms of distance-regular graphs of small diameter"* (`arXiv:2611.39247`).

## Executive Summary of New Results Beyond the Paper

1. **Exact Closed-Form SRG Classification & Multiplicity Finiteness Theorem for ALL $w_1 = w_3$ Antipodal Diameter-3 DRGs:**
   - The boundary case $w_1 = w_3$ separates Corollary 9 (`thm:three-value`) from Theorem 12 (`thm:diam3-rigidity`) and refutes Geertsema–Godsil–Guo's `[Lemma 2.3]`.
   - We prove universally that EVERY non-bipartite antipodal diameter-3 DRG with $w_1 = w_3$ has exact integer parameters
     $$\sigma = r - 1, \quad k = (r - 1)(c + 1), \quad \tau = -(c + 1), \quad a_1 = r - 2, \quad n = r(rc + r - c),$$
     and its Theorem 6 primitive strongly regular quotient graph $Y$ is **always**
     $$Y = \mathrm{SRG}\bigl(r(rc + r - c),\; (r - 1)(c + 2),\; r - 2,\; c + 2\bigr)$$
     with integer eigenvalues $r_Y = r - 2$ and $s_Y = -(c + 2)$ (satisfying $k_Y(k_Y - \lambda_Y - 1) = \mu_Y(v_Y - k_Y - 1)$ identically for all $(r, c)$).
   - **New Finiteness Obstruction:** Via the exact polynomial identity
     $$k_Y + (v_Y - 1)r_Y + r(r - 1)^2(r - 2) = (r + c)(r - 1)^3,$$
     integrality of the multiplicity $m_\tau = \frac{k_Y + (v_Y - 1)r_Y}{r + c}$ holds **if and only if $(r + c) \mid r(r - 1)^2(r - 2)$**!
   - Consequently, for each fixed fiber size $r \ge 3$, only **finitely many** $c$ are feasible: for $r = 3$, $(3 + c) \mid 12$ forces **$c \in \{1, 3, 9\}$** (at most **3** intersection arrays in the entire universe, with $c = 1$ giving $L(\mathrm{Pet}) \to GQ(2, 2) = \mathrm{SRG}(15, 6, 1, 3)$ and $r = 4, c = 2$ giving $GQ(3, 3) = \mathrm{SRG}(40, 12, 2, 4)$).

2. **Sharpening of Remark 10: $L(\mathrm{Petersen})$ Is a CORE (Not Merely a Pseudocore!):**
   - Built $L(\mathrm{Pet})$ (`15` vertices) from scratch, verified all `105` distances & `{4, 2, 1; 1, 1, 4}`, exact Gram matrix $E^2 = 3E$, $E\mathbf{1} = 0$, and $Y = GQ(2, 2) = \mathrm{SRG}(15, 6, 1, 3)$.
   - Exhaustively proved $\omega(L(\mathrm{Pet})) = 3$ while $L(\mathrm{Pet})$ admits **zero** proper $3$-colorings ($\chi(L(\mathrm{Pet})) = 4$, since the Petersen graph is a snark!). Combined with Corollary 9 (pseudocore), $L(\mathrm{Pet})$ cannot map into any clique, upgrading Remark 10 to **$\mathrm{Core}(L(\mathrm{Pet})) = L(\mathrm{Pet})$**!

3. **Self-Contained 1-Line Linear $K_3$-Retraction of the 729-Vertex Dual Ternary Golay Coset Graph $\Gamma$:**
   - Proposition 13 cites `[BBH2007]` for $\chi(\Gamma) = 3$. We observe that **every single one of the 11 columns $h_1, \dots, h_{11}$** of the parity-check matrix $H$ has coordinate sum $\equiv 1 \pmod 3$, so the 1-line linear map
     $$\psi(x_1, \dots, x_6) = \Bigl(\sum_{j=1}^6 x_j \bmod 3\Bigr) e_1$$
     is an explicit retraction of $\Gamma$ onto the triangle $K_3 = \{0, e_1, 2e_1\}$ (certified across all `729` vertices and all `8,019` edges, alongside exact BFS certification of `{22, 20, 18, 2, 1; 1, 2, 9, 20, 22}` and Ge–Knauer–Koolen's retraction $\rho$ onto $H(2, 3)$!).

4. **First-Principles Shrikhande & 256-Vertex Doob Graph $D(2, 0)$ Certification + Universal Lean 4 Proofs of Theorems 7 & 12:**
   - Verified $\mathrm{Sh} = \mathrm{SRG}(16, 6, 2, 2)$ ($\omega = 3 < \chi = 4$, exhaustive non-3-colorability) and $D(2, 0) = \mathrm{Sh} \square \mathrm{Sh}$ (`256` vertices, `{12, 9, 6, 3; 1, 2, 3, 4}`, retraction $(x_1, x_2) \mapsto (x_1 + x_2, 0)$ across all `1,536` edges), plus full Lean 4 formalizations of Theorem 7's $D \le 4$ contradiction chain and Theorem 12's Diophantine coprimality proof.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_drg_cores_small_diameter_sharp.py](src/verify_drg_cores_small_diameter_sharp.py) — pure-stdlib exact $\mathbb{Z}/\mathbb{Q}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [drg_cores_small_diameter_sharp_cert.json](certificates/drg_cores_small_diameter_sharp_cert.json)
  - SHA-256: `1ef22a603c86977f7190891a6492a197996c91564406cfe35976506e34f85e17`
- **Zero-Dependency Lean 4.36.0 Formalization:** [DrgCoresSmallDiameterSharp.lean](lean/DrgCoresSmallDiameterSharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
