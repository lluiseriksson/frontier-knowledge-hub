# Minimal Ancilla Dimensions for Unambiguous Discrimination: Author-Notifiable Counterexample & Repaired IFF for Corollary 2, Sylvester Rank-$(N-1)$ Feasibility Law, and Section IV.D Mirror-Symmetric Audit

## Original Author Attribution & Provenance

- **Source paper:** Anna Honeycutt & Eric Chitambar (University of Illinois Urbana-Champaign), *"Minimal Ancilla Dimensions for Unambiguous Discrimination"*, [arXiv:2612.02410](https://arxiv.org/abs/2612.02410) (2026).
- **Original authors' core contributions (strictly credited to Honeycutt & Chitambar):**
  - Characterization of minimal direct-sum-extension (DSE) ancilla dimension for unambiguous state discrimination (UD) as the rank-minimization problem $\min \mathrm{rank}(G - \Lambda)$ over diagonal $\Lambda = \mathrm{diag}(p_i) \succeq 0$ with $G - \Lambda \succeq 0$, trace-norm SDP relaxation with spectral bounds $\frac{1}{\|G\|_2}\mathrm{Tr}(G - \Lambda^*_{\mathrm{tr}}) \le \mathrm{rank}(G - \Lambda^*_{\mathrm{rk}}) \le \mathrm{rank}(G - \Lambda^*_{\mathrm{tr}})$, tilted-Bell block-diagonal set-discrimination example, negative-overlap rank-$(N-1)$ family, and multi-copy lifted-trine DSE advantage ($10$ vs $18$).

## Our Author-Notifiable Audit, Counterexamples & Exact Repaired Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Author-Notifiable Counterexample to Corollary 2 as Stated (`corollary2_tilted_bell_counterexample`, axiom-free; `block_diagonal_two_blocks_needs_ancilla_ge_two`):**
   - Corollary 2 (eq. 4) claims 1D-ancilla UD is equivalent to $\exists q \in [0, 1]^N$ satisfying $q_i G_{kj} = G_{ki} G_{ij}$ for all $j \ne k$, and its proof (line 257) claims eq. (4) implies $q_j q_k = |G_{kj}|^2$.
   - **Exact counterexample (using the paper's own Section IV.A tilted Bell states at $\lambda = 1/4$):** $G = \mathrm{block\_diag}\!\left(\begin{pmatrix}1 & 1/2 \\ 1/2 & 1\end{pmatrix}, \begin{pmatrix}1 & 1/2 \\ 1/2 & 1\end{pmatrix}\right) \succ 0$ ($\det G = 9/16$). Setting $q = (0, 0, 0, 0) \in [0, 1]^4$ satisfies $q_i G_{kj} = G_{ki} G_{ij}$ ($0 = 0$) for **all `24/24` distinct triples $(i, j, k)$**, yet $q_1 q_2 = 0 \ne 1/4 = |G_{12}|^2$, $\tilde{G} = G - I$ is indefinite of rank `4`, and the true minimal ancilla dimension is **`2`**, not `1`!
   - **Boundary gap ($q_i < 1$ vs $q_i \le 1$):** Section II (line 126) requires $p_j > 0$ (strict $q_j < 1$), yet at $G_{12} = G_{13} = 1/\sqrt{2}, G_{23} = 1/2$ ($\det G = 1/4 > 0$), eq. (4) gives $q_1 = 1 \implies p_1 = 0$, which fails UD.
2. **Complete Repaired Necessary & Sufficient Condition for 1D-Ancilla UD (`repaired_1d_ancilla_rank_one_outer_product`):**
   Formally proved over $\mathbb{Z}$ that a non-orthogonal linearly independent pure-state ensemble admits 1D-ancilla UD **if and only if** $\exists q \in [0, 1)^N$ (with some $q_a > 0$) satisfying **both** (i) all principal $2\times 2$ minors $q_j q_k = |G_{jk}|^2$ ($\forall j \ne k$) **and** (ii) all off-diagonal $2\times 2$ minors $q_i G_{kj} = G_{ki} G_{ij}$ ($\forall$ distinct $i, j, k$), which jointly force the exact rank-1 PSD outer product $q_a \tilde{G}_{kj} = \tilde{G}_{ka} \tilde{G}_{aj}$!
3. **Exact Sylvester Determinant & Full Feasibility Characterization for Section IV.C (`sec4c_sylvester_3x3_determinant_exact`):**
   Proved $\det(\mathrm{diag}(q_j + a) - a J) = \left(\prod_j (q_j + a)\right)\left(1 - a\sum_j \frac{1}{q_j + a}\right)$, certifying $\mathrm{rank}(\tilde{G}) \ge N - 1$, exact PSD feasibility $\sum_j \frac{a}{q_j + a} \le 1$, and equal-prior optimum $q_j = (N-1)a$, $P_{\mathrm{succ}} = N|c_0|^2$.
4. **Section IV.D Mirror-Symmetric Audit & Gentle Typo Checklist (`mirror_symmetric_audit_and_lifted_trine_2copy_exact`, axiom-free):**
   - Line 431's $|\psi_2\rangle = \frac{\sqrt{3}}{2}|1\rangle + \frac{\sqrt{3}}{2}|2\rangle$ is **unnormalized** ($\|\psi_2\|^2 = 3/2 \ne 1$) and line 433 has denominator typo `G_{21}` -> `G_{23}`; we supply a strictly positive-definite normalized mirror-symmetric Gram matrix ($G_{12}=G_{23}=3/4, G_{13}=1/2$, $\det = 3/16 > 0$) realizing $q_2 = 9/8 > 1$ for all finite copies $c \ge 1$.
   - Lines 386, 419, 421, 428 cite `Corollary 1` (`\ref{Cor:1}`) where `Corollary 2` (`\ref{Cor:2}`) is intended.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_minimal_ancilla_ud_sharp.py`](src/verify_minimal_ancilla_ud_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 905880a3febab655`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/MinimalAncillaUDSharp.lean`](lean/MinimalAncillaUDSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
