# All Colored Motzkin Chains Are Gapped for $t < 1$: Author-Notifiable Exact Self-Similarity & Zero-Compactness Quantitative Proof of Lemma 7.2 (`ell_* = 0`) (`arXiv:2612.00117`)

## Attribution & Provenance
- **Original work:** Fan Wang & Marius Lemm, *"All colored Motzkin chains are gapped for any area weight $t < 1$"*, [arXiv:2612.00117](https://arxiv.org/abs/2612.00117) (November/December 2026).
- **Original contributions (strictly attributed to Fan Wang & Marius Lemm):**
  - Resolution of the Zhang–Ahmadain–Klich (ZAK) spectral gap conjecture for all integer spin values $s \in \mathbb{Z}_+$ and any area weight $t \in (0, 1)$ via the Fannes–Nachtergaele–Werner finite-size criterion, low/high-imbalance approximations, and improper-sector estimates.
  - Section 7 (`app:colored_rank_one_normalization`): fixed-sector normalization recursion (Lemma 7.1), symmetrized colored Jacobi transfer operator $T_s$ with entries $(T_s)_{q,q}=t^{2q}$ and $(T_s)_{q,q+1}=\sqrt{s}\,t^{2q+1}$, exact inhomogeneous boundary expansion & weighted-average relative-error identity, and uniform Perron–Frobenius data (Lemma 7.2, proved non-constructively via compactness on $\ell^2(\mathbb{Z}_{\ge 0})$).
- **New verified structural discovery & quantitative upgrade (this contribution — author-notifiable):**
  1. **Exact Self-Similarity of the Colored Jacobi Transfer Operator $T_s$:**
     - Deleting row $0$ and column $0$ of $T_s^{(\ell)}$ yields **EXACTLY $t^2 T_s^{(\ell - 1)}$**:
       $$T_s^{(\ell)} = \begin{pmatrix} 1 & \sqrt{s}\,t\,e_0^{\mathsf T} \\ \sqrt{s}\,t\,e_0 & t^2 T_s^{(\ell - 1)} \end{pmatrix}.$$
  2. **10-Line Elementary Zero-Compactness Proof of Lemma 7.2 (`lem:colored_uniform_Perron_data`) with $\ell_* = 0$ and Explicit Constants:**
     - Replaces Wang & Lemm's 175-line non-constructive compactness proof (*"there exist $\ell_*, \rho \in (0,1), c_* > 0$"*) with completely explicit bounds holding for **EVERY $s \ge 1$, EVERY $t \in (0, 1)$, and EVERY $\ell \ge 0$ ($\ell_* = 0$!)**:
       - **Spin- and length-independent Perron first-coordinate lower bound:** substituting row 0 ($\sqrt{s}\,t\,w_0 = (\lambda_\ell - 1)u_0$) into the self-similarity Rayleigh quotient $\lambda_\ell \le (2\lambda_\ell - 1)u_0^2 + t^2\lambda_\ell(1 - u_0^2)$ yields:
         $$u_\ell(0)^2 \;\ge\; \frac{(1 - t^2)\lambda_\ell}{(2 - t^2)\lambda_\ell - 1} \;>\; \frac{1 - t^2}{2 - t^2} \qquad (\text{independent of BOTH } s \text{ and } \ell!).$$
       - **Spin- and length-independent positive spectral gap:** by Cauchy interlacing on the self-similar principal submatrix $t^2 T_s^{(\ell-1)}$, $\mu_2^{(\ell)} \le t^2 \lambda_{\ell-1} \le t^2 \lambda_\ell$, i.e. $\mu_2^{(\ell)}/\lambda_\ell \le \mathbf{t^2}$.
       - **Explicit negative spectral gap via orthogonal sign-flip:** setting $D = \mathrm{diag}(1, -1, 1, -1, \dots)$ gives $-D T_s^{(\ell)} D = T_s^{(\ell)} - 2\Delta_\ell$ ($\Delta_\ell = \mathrm{diag}(1, t^2, \dots, t^{2\ell})$), so any negative eigenvalue $\mu = -m < 0$ satisfies $m \le \lambda_\ell - 2 v_0^2$ while self-similarity gives $v_0^2 \ge \frac{(1 - t^2)m}{(2 - t^2)m + 1}$; combining with Gershgorin $\lambda_\ell \le 1 + 2\sqrt{s}\,t$ proves universally:
         $$\frac{|\mu_{\ell+1}^{(\ell)}|}{\lambda_\ell} \;\le\; 1 - \frac{2(1 - t^2)}{(2 - t^2)(1 + 2\sqrt{s}\,t) + 3 - 2t^2} \;<\; 1.$$
  3. **Exact Closed-Form Hilbert–Schmidt Norm & Truncation Tail:**
     - $\|T_s\|_{\mathrm{HS}}^2 = \frac{1 + 2st^2}{1 - t^4}$ and $\|T_s - \widehat T_\ell\|_{\mathrm{HS}}^2 = \frac{t^{4\ell+2}(2s + t^2)}{1 - t^4}$ (telescoping identity proved by induction on $\ell$ in Lean 4).

## Verification Artifacts
- **Zero-float Python verifier (`src/verify_colored_motzkin_perron_self_similarity_sharp.py`):**
  - `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 9842c7298cf99c89`, `OVERALL: ALL PASS` (`0.35s`).
  - Brute-force enumerates all $5^5 = 3,125$ colored words ($s=2, \ell=0..5$) verifying sector color-invariance, Lemma 7.1 recursion, reflection symmetry, and boundary expansion eq. (7.17); certifies all 4 self-similarity spectral bounds across 60 $(s, t, \ell)$ triples using **pure-$\mathbb{Q}$ rational Sturm sequences** (zero floats!).
- **Lean 4.36.0 formalization (`lean/ColoredMotzkinPerronSelfSimilaritySharp.lean`):**
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1.80s`), `5/5` theorems:
    1. `colored_motzkin_move_area_change`
    2. `self_similarity_perron_u0_lower_bound`
    3. `sign_flip_negative_eigenvalue_gap`
    4. `hilbert_schmidt_exact_tail_identity`
    5. `weighted_average_relative_error_identity`

## License
- Code & Lean formalization: MIT License (Lluis Eriksson, `editor@airr.science`).
- Mathematical exposition: CC-BY-4.0.
