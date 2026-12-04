# arXiv:2612.04921 — Matrix Polynomial Linearizations, Weighted Shifts, and Constructive Verification of the Counterexample to Köthe's Conjecture

- **Paper:** Pace P. Nielsen & Manuel L. Reyes, *Understanding the counterexample to Köthe's conjecture*, [arXiv:2612.04921](https://arxiv.org/abs/2612.04921) (`math.RA`).
- **Scope & Verification:** Zero-float exact verifier ([verify_koethe_counterexample_linearization.py](src/verify_koethe_counterexample_linearization.py), `OVERALL: ALL PASS`, `135 ms`, SHA-256 `dcfe4dd2d9f8ab367d747bcf0f53a4252c5cbf3be545dd018d9aa6218a90e9f4`) + 20-theorem zero-dependency constructive Lean 4.36.0 formalization ([KoetheCounterexampleLinearization.lean](lean/KoetheCounterexampleLinearization.lean), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary & Key Findings

1. **Universal Constructive Ring-Theoretic Core (`T1`–`T7`, `T15`–`T18`):**
   - Formalized **Lam (5.10A)** (`T1`: left-invertibility of $1 - gz$ in $R[z]$ of degree $\le d$ forces $p_k = g^k$ and $g^{d+1} = 0$) and the **Neumann series** two-sided inverse (`T2`) over an arbitrary associative ring `AssocRing R`.
   - Formalized **Remark 2.6 / Theorem 2.5(1)** in arbitrary matrix dimension $m + 1$ (`T3`): for any matrix $A$ and vector $\mathbf{g} = (1, g_2, \dots, g_{m+1})^T$ with $A\mathbf{g} = (g, g_2, \dots, g_{m+1})^T$, left-invertibility of $I - \operatorname{diag}(z, 1, \dots, 1)A$ of $z$-degree $\le d$ forces $g^{d+1} = 0$ constructively, covering simultaneously the canonical graph linearization, suffix-sharing linearizations, and factored linearizations.
   - Formalized **Section 3** (`T5`–`T7`): Lemma 3.4(1) unit-weight shift eigenvector $S_w v = v$ ($v_0 = 1$, proving $1 - S_w$ is not invertible in $\mathrm{BT}(R)$), Lemma 3.4(2) exact power formula $(S_w^n v)_i = (w_i \cdots w_{i+n-1}) v_{i+n}$, and Lemma 3.6 well-supportedness criterion $p_j(t) \ne 0$ in $F(t)$.
   - Formalized **Section 5** (`T15`–`T17`): Corollary 5.2 closed-form powers showing $L_1, L_2$ are nil left ideals and $R_1, R_2$ are nil right ideals with $M_2(I) = L_1 + L_2 = R_1 + R_2$; the $(1-a)^{-1}(1 - a - bt - ct^2) = 1 - b't - c't^2$ reduction (`T16`); and the **Amitsur Remark 7** explicit unimodular companion-matrix diagonalization $E_L (I_2 - Ct) E_R = \operatorname{diag}(1, 1 - b't - c't^2)$ over any `AssocRing S`, proving directly that nilpotence of $C^2 \in M_2(I)$ would force two-sided invertibility of $1 - b't - c't^2$ (`T17`).

2. **Finding F1 — Lemma 4.6 Parameter Refinement (`c_safe` Bound, lines 1048–1068, `T12`–`T13`):**
   - In Lemma 4.6 (`lem:initial product zero`), line 1048 chooses $c$ so that $\ell - k + \deg(u) + \deg(u') \le \ell + c - 1$, and line 1065 imposes $\ell > c/(d\varepsilon)$.
   - When the minimal unspecified index $k$ is large enough that $k > 1 + \max\deg(u) + \max\deg(u')$ (e.g. $k = 5, \deg(u) = \deg(u') = 1 \implies c_{\mathrm{naive}} = -2$), a naive minimal $c$ is nonpositive, so $\ell > c/(d\varepsilon)$ no longer enforces $\ell > 0$ (required for $\ell = tM \ge M > k$).
   - **Constructive Repair (`T12`–`T13`):** Defining $c_{\mathrm{safe}} := 1 + D_u + D_v \ge 1$ and taking any integer multiple $t \ge c_{\mathrm{safe}}$ with $\ell = tM, q = t q_0$ guarantees BOTH $\ell \ge M > k$ AND $qd \ge \ell + c_{\mathrm{safe}} \ge s$ uniformly in pure `Nat` arithmetic (using the exact gap $d q_0 - M \ge 1$ from Definition 4.3).
   - Also certified the exact integer criterion of **Lemma 4.4** (`T10`: $L(dq_0 - M) > dn \iff d(Lq_0 - n) > LM$, with uniform constructive witness $L_0 = dn + 1$), the **$d \ge 2$ necessity** (`T8`), **$M \mid M'$ invariance** (`T9`), the **Lemma 4.5 Segre dimension inequality** $\sum d_i + 1 \le \prod (d_i + 1)$ (`T11`), and **Lemma 4.7** recurring zero window $N' = M + N - 1$ (`T14`).

3. **Finding F2 — Strengthening of the LLM Suffix-Sharing Linearization (lines 598–605) & Ungraded Converse for Factored $2 \times 2$ Linearizations (lines 588–595, `T4`, `T18`):**
   - For Example 2.3 ($g = a + 7b - a^2bcb + 9cab$), merging the duplicate proper suffix $b$ reduces the canonical $7 \times 7$ matrix $\Lambda_g(z)$ to a $6 \times 6$ suffix-sharing linearization $\Lambda_g^{\mathrm{suf}}(z)$ (`T18`, verified symbolically in $\mathbb{Z}\langle a,b,c\rangle[z]$).
   - Beyond line 604 (which states only Theorem 2.5(1) for suffix-sharing linearizations), we prove and certify across $n = 1, \dots, 8$ that $(\Lambda_g^{\mathrm{suf}})^n_{11} = (\Lambda_g)^n_{11}$ identically AND that generalized Lemma 2.4(2) holds via finite prefix-branch sums at $n = 7, 8$ (two branches from shared suffix $b$: $-a^2bc\,z$ of length 4 and $9ca\,z$ of length 2), so **Theorem 2.5(2) also holds** for suffix-sharing linearizations.
   - For the $2 \times 2$ factored linearization $\Lambda'_g = \begin{pmatrix} 0 & az \\ a+b & 0 \end{pmatrix}$ of $g = a(a+b)$ (lines 588–595), `T4` proves universally in **any ungraded associative ring** that $(\Lambda')^{2k} = \operatorname{diag}(g^k, ((a+b)a)^k)$ and $g^n = 0 \implies (\Lambda')^{2n+1} = 0$, strictly strengthening Theorem 2.5(2) (no grading hypothesis required).

4. **Concrete Two-Stage Section 4 Execution Certified Over $\mathbb{Q}^3 \setminus \{\mathbf{0}\}$ (`T19`–`T20`):**
   - Executed the iterative $M$-good weight-assignment pipeline end-to-end across $M_0 = 1 \mid M_1 = 5$ ($q_1 = 3 > 5/2$) $\mid M_2 = 15$ ($q_2 = 8 > 15/2$) on $f_1 = x_0 + x_1 x_2 + x_2 x_0$ and $f_2 = x_0 x_1 + x_1 x_2 + x_2^2$.
   - Kernel-certified in `T19` that all 15 residue classes are well-supported ($\ne (0,0,0)$), single pencils at generic residues are nonzero (rank 2 over $\mathbb{Q}(z)$), and EVERY length-6 window ($N'_1 = 5 + 2 - 1 = 6$) for $f_1$ and EVERY length-17 window ($N'_2 = 15 + 3 - 1 = 17$) for $f_2$ vanishes identically in $M_3(\mathbb{Z}[z])$.

## Artifacts
- Verifier: [verify_koethe_counterexample_linearization.py](src/verify_koethe_counterexample_linearization.py)
- Certificate: [koethe_counterexample_linearization_cert.json](certificates/koethe_counterexample_linearization_cert.json)
- Lean 4.36.0 Proof: [KoetheCounterexampleLinearization.lean](lean/KoetheCounterexampleLinearization.lean)
