# Weighted Digit Sums and Generalised Takagi Functions (`arXiv:2612.01707`): Proposition 4.1 Matrix Repair & JSR=b, Circle-Limit & Composite-Base Fourier (`b \nmid N`) Repairs, and Exact Littlewood Involution

- **Original Paper:** Michael Coons, Samuel Coyle & Dylan Wood, *"Weighted digit sums and generalised Takagi functions"*, [arXiv:2612.01707](https://arxiv.org/abs/2612.01707) (2026).
- **Author Attribution & Provenance:** All original definitions ($D_{b,\xi,w}$, $\mathcal{D}_{b,\xi,w}$, $T_{b,w}$, $\tau_{b,\xi,w}$, $3\times 3$ matrices $\mathbf{D}_r$, root-of-unity polygons, Fourier framework, and Littlewood polynomial link) are due to **Michael Coons, Samuel Coyle & Dylan Wood** (`arXiv:2612.01707`). The five mathematical repairs, counterexamples, JSR certificate, and Lean 4 formalizations below are independent verified contributions by **Lluis Eriksson** (`editor@airr.science`).
- **Verification Artifacts:**
  - Pure-stdlib zero-float verifier: [verify_takagi_repairs.py](src/verify_takagi_repairs.py) (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 2dfce232d662dbda`, `OVERALL: ALL PASS`)
  - Formal proof: [TakagiRepairs.lean](lean/TakagiRepairs.lean) (Lean 4.36.0 `-DwarningAsError=true`, **6/6 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`)
- **Licenses:** Code & Lean 4 formalization under MIT; exposition under CC-BY-4.0.

---

## 1. Original Authors' Results (`arXiv:2612.01707`)

Coons, Coyle & Wood introduce base-$b$, complex-parameter $\xi$, zero-sum weighted digit deficit functions $D_{b,\xi,w}(n)$ and partial sums $\mathcal{D}_{b,\xi,w}(n)$, linking them via Proposition 3.2 to generalised Takagi functions $\tau_{b,\xi,w}(x) = \sum_{n \ge 0} T_{b,w}(b^n x)(\xi/b)^n$, establishing $b$-regularity via $3\times 3$ matrices $\mathbf{D}_r$ (Proposition 4.1), root-of-unity polygon limits (Proposition 4.3), odd/even maxima (Section 5.1), Fourier expansions (Lemma 5.3 & Proposition 5.4), and Littlewood polynomial self-symmetries (Section 5.3).

## 2. Our Verified Mathematical Repairs & Original Certificates

1. **Proposition 4.1 (`prop:Disbreg`) Matrix Representation Repair & Exact JSR = $b$ Certificate:**
   - **Refutation:** Proposition 4.1 writes $\mathcal{D}_{b,\xi,w}(n) = \mathbf{e}_1^T \mathbf{D}_{b_0}\cdots\mathbf{D}_{b_{s-1}}\mathbf{D}_{b_s}(0,0,\xi)^T$. Because the recurrence $\mathbf{w}(bn+r) = \mathbf{D}_r \mathbf{w}(n)$ holds only for $n \ge 1$ (not $n = 0$), applying $\mathbf{D}_{b_s}$ to $\mathbf{w}(0) = (0,0,\xi)^T$ fails for every $b \ge 2$ at $n = 1$ (giving $b-1 \ne 0 = \mathcal{D}(1)$) and at $n = b+1$.
   - **Repair & Verification:** Dropping the rightmost factor $\mathbf{D}_{b_s}$ gives the exact universal identity $\mathcal{D}_{b,\xi,w}(n) = \mathbf{e}_1^T \mathbf{D}_{b_0}\cdots\mathbf{D}_{b_{s-1}}(0,0,\xi)^T$, exhaustively verified across **2,859 exact $(b,\xi,n)$ triples** ($b \in \{2,\dots,6\}$, $\xi \in \{1, 2/3, -1/2\}$, $1 \le n \le \min(b^4, 300)$).
   - **Exact Spectrum & Joint Spectral Radius (Lean 4 `matrix_Dr_spectrum_and_eigenvector`):** Every $\mathbf{D}_r$ has exact spectrum $\{b, 1, \xi\}$, nonnegative upper-left $2\times 2$ row sums equal to $b$, and common right eigenvector $(1, 1, 0)^T$ of eigenvalue $b$, certifying $\mathrm{JSR}(\{\mathbf{D}_0, \dots, \mathbf{D}_{b-1}\}) = b$ whenever $|\xi| \le b$.

2. **Proposition 4.3 (Circle Limit Formula Repair):**
   - **Refutation:** The paper states $\lim_{b\to\infty}\tau_{b,1,w_b}(x) = \frac{\exp(2\pi x) + i}{2\pi}$, which misses $i$ in the exponent and flips the sign (evaluating to $\frac{1+i}{2\pi} \ne 0$ at $x=0$ and growing past $85$ at $x=1$).
   - **Repair:** The exact limit is $\int_0^x e^{2\pi i t}\,dt = \frac{e^{2\pi i x} - 1}{2\pi i} = \frac{i(1 - e^{2\pi i x})}{2\pi}$, verified over exact Gaussian rationals $\mathbb{Q}[i]$ at $x \in \{0, 1/4, 1/2, 3/4, 1\}$ (all lying on $|2\pi z - i|^2 = 1$) alongside the exact $b=4$ square tent nodes.

3. **Proposition 5.4 (Composite-Base Fourier Divisibility Repair: $b \nmid N$, NOT $\gcd(b, N) = 1$):**
   - **Refutation & Exact Summation-by-Parts Proof (Lean 4 `fourier_summation_by_parts_jumps`, `prop5_4_composite_base_witness`):** Besides the typo $|n| = 2^m N$ (should be $b^m N$), line 414 imposes $\gcd(b, N) = 1$, which **drops nonzero Fourier modes for every composite base $b \ge 4$** (e.g., $b=4, n=2$: $\gcd(4,2) = 2 > 1$ yet $c_2 = -\frac{1}{2\pi^2} \ne 0$; restricting to $\gcd(4,N)=1$ omits exactly $20\%$ of the total Fourier mass at $x=0$!).
   - By exact summation by parts on $\mathbb{Z}/b\mathbb{Z}$, $4\pi^2 n^2 a_n = -2b + 2\sum_{k=0}^{b-1} e^{-2\pi i n k/b}$, proving $a_n = -\frac{b}{2\pi^2 n^2}$ whenever **$b \nmid n$** and $a_n = 0$ iff $b \mid n$, so $c_n = -\frac{1}{2 b^{m-1} \pi^2 N^2}$ for the unique factorization $|n| = b^m N$ with **$b \nmid N$**.

4. **Section 5.3 (Littlewood Polynomial Degree, Diagonal Self-Similarity & Complement Involution Repair):**
   - **Degree:** $\frac{1}{z}D_{2,z,w}(n) = \sum_{j=0}^{s-1}(-1)^{b_j}z^{s-1-j}$ has degree $s-1$ with no extra $z$ factor.
   - **Diagonal Self-Similarity:** The paper's scalar scaling $(z/2)^s I_2$ holds only at $z = 1$; for general roots $z$ (certified in exact $\mathbb{Q}(\sqrt{5})$ at $n = 12$, $z = \frac{-1+\sqrt{5}}{2}$!), the true affine self-similarity uses the diagonal matrix $\mathrm{diag}(2^{-s}, (z/2)^s)$.
   - **Positive Complement Involution (Lean 4 `littlewood_complement_involution`):** Line 484 sets $m = 2^{\lfloor\log_2 n\rfloor} - 1 - n < 0$ (strictly negative for all $n \ge 2$!). The repaired involution $m = 3\cdot 2^{\lfloor\log_2 n\rfloor} - 1 - n \in [2^s, 2^{s+1}-1]$ flips all lower $s$ bits while preserving the leading $1$ and satisfies $D_{2,z,w}(m) = -D_{2,z,w}(n)$.

5. **Section 5.1 Odd/Even Maxima Audit (Lean 4 `exact_takagi_maxima_identities`):**
   - Verified $M_{\mathrm{odd}}(b) = \frac{b+1}{4}$ (fixed point $x=1/2$) and $M_{\mathrm{even}}(b) = \frac{b(b+2)}{4(b+1)}$ (period-2 orbit $x_1 = \frac{b}{2(b+1)} \leftrightarrow x_2 = \frac{b+2}{2(b+1)}$) for all $b \in \{2,\dots,9\}$ and in Lean 4.
