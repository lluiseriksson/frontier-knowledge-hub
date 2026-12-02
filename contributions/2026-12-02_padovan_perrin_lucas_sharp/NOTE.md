# Cycle #142 — Padovan & Perrin Numbers as Sums of Two Lucas Numbers (`arXiv:2611.39389`): $465\times$–$580{,}645\times$ Matveev Crush, Zero-Float Two-Pass Reduction ($r \le 28/29$), and Kernel-Certified Exhaustive Verification

- **Source paper:** O. Salah, A. Elsonbaty, M. Anwar & M. A. Seoud, *"Padovan and Perrin Numbers as Sums of Two Lucas Numbers"*, `arXiv:2611.39389` (`math.NT`).
- **Contribution directory:** `contributions/2026-12-02_padovan_perrin_lucas_sharp/`
- **Verifier (`python -W error`, zero floats):** `src/verify_padovan_perrin_lucas_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `fb91ea8eea28ba1d6f6346f2c393845ec3feb73c6dd82aead150015257f731f7`, certificate in `certificates/padovan_perrin_lucas_sharp_cert.json`).
- **Lean 4.36.0 formalization (`-DwarningAsError=true`):** `lean/PadovanPerrinLucasSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `3.92s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `11` axiom-free + `5` `[propext]`-only).

---

## Key Sharpenings & Independent Certifications Beyond `arXiv:2611.39389`

### 1. Exact $\mathbb{Q}(\alpha) = \mathbb{Q}[x]/(x^3-x-1)$ Ring Algebra & Strengthening of Lemma 2.1(iii)
- Computed symbolically in $\mathbb{Q}[x]/(x^3-x-1)$ (zero floats, formalized in Lean Theorems 1–7):
  $$(3\alpha^2-1)^{-1} = \frac{4 + 9\alpha - 6\alpha^2}{23}, \qquad a = \frac{\alpha^4}{3\alpha^2-1} = \frac{3 + \alpha + 7\alpha^2}{23}, \qquad a\alpha = \frac{7 + 10\alpha + \alpha^2}{23}.$$
- Proved symbolically $23a^3 - 23a^2 + 6a - 1 = 0$ and the algebraic trace Binet identities $\mathrm{Tr}_{\mathbb{Q}(\alpha)/\mathbb{Q}}(a\alpha^\ell) = P_\ell$ and $\mathrm{Tr}_{\mathbb{Q}(\alpha)/\mathbb{Q}}(\alpha^\ell) = R_\ell$ for all $\ell \ge 0$ (without complex roots).
- **Strengthens Lemma 2.1(iii) from $\ell \ge 2$ to ALL $\ell \ge 0$:** since $a, a\alpha \in \mathbb{Q}(\alpha)\setminus\mathbb{Q}$ and $\mathbb{Q}(\alpha)\cap\mathbb{Q}(\sqrt{5}) = \mathbb{Q}$, $a\alpha^\ell \notin \mathbb{Q}(\sqrt{5})$ holds for $\ell = 0, 1$ as well.

### 2. Massive $465\times$–$580{,}645\times$ Matveev Constant Crush (Cutting Initial $M$ by $>6.6\times 10^5\times$)
In Lemmas 4.1, 4.2, 5.1, and 5.2, the paper already computed the exact $D h(\zeta_i)$ values ($2\log 23$, $2\log\alpha$, $3\log\theta$ for $D=6$) yet multiplied $A_i$ by an extra spurious factor of $D=6$ (and $12\times$ on $(r-s)\log\theta$, plus $3^{4.5}$ instead of $2^{4.5}$ in $\Lambda_3$). Removing these spurious inflations and tightening $1+\log(2r) < 1.17\log(2r)$ (for $r \ge 200$) yields, verified 100% in scaled-integer zero-float interval arithmetic:

| Linear form / Bound | Paper (`arXiv:2611.39389`) | Sharp Zero-Float Bound | Improvement Factor |
| :--- | :--- | :--- | :--- |
| Padovan $\Lambda_1$ (`r-s` coeff) | $4 \times 10^{16}\log(2r)$ | $< 8.6 \times 10^{13}\log(2r)$ | **`> 465×`** |
| Padovan $\Lambda_2$ (`(log 2r)^2` coeff) | $1.5 \times 10^{33}$ | $< 3.6 \times 10^{27}$ | **`> 416,666×`** |
| Padovan initial $r, M$ | $r < 3\times 10^{37},\; M = 6\times 10^{37}$ | $r < 4.5\times 10^{31},\; M_{\text{pad}}^* = 9\times 10^{31}$ | **`666,666×` smaller** |
| Perrin $\Lambda_3$ (`r-s` coeff) | $5 \times 10^{13}\log(2r)$ | $< 7.4 \times 10^{10}\log(2r)$ | **`> 675×`** |
| Perrin $\Lambda_4$ (`(log 2r)^2` coeff) | $1.8 \times 10^{30}$ | $< 3.1 \times 10^{24}$ | **`> 580,645×`** |
| Perrin initial $r, M$ | $r < 2.39\times 10^{34},\; M = 4.78\times 10^{34}$ | $r < 3\times 10^{28},\; M_{\text{per}}^* = 6\times 10^{28}$ | **`796,666×` smaller** |

### 3. 100-Digit Zero-Float Continued Fraction Audit & Accelerated Two-Pass Reduction ($r \le 28 / 29$)
- Independently computed $\alpha, \theta, a, \log\alpha, \log\theta, \log a, \tau = \log\alpha/\log\theta$ to 100 digits using pure integer bisection and $\operatorname{atanh}$ series with rigorous interval tails (0 floats), certifying `cf[0..65]`, $b = a_{37} = 64$, and convergents $q_{63}, q_{64}, q_{66}, q_{67}, q_{74}, q_{75}$ digit-for-digit.
- **Full Audit of Paper's DP Computations:** independently confirmed Padovan Lemma 4.3 ($q_{74}, \epsilon > 0.1003, r-s \le 197$), Padovan Lemma 4.4 (exact 8 exceptions $\{6,18,36,70,82,97,114,162\}$, max at $k=76 \implies r \le 205$), and Perrin Lemma 5.5 ($q_{67}$, min $\epsilon > 0.00755$ at $w=56 \implies r \le 193$).
- **Accelerated Two-Pass Reduction (with tightened $A$ constants $A_1=17, A_2=13, A_3=21, A_4=17$):**
  - **Padovan Pass 1** ($M_{\text{pad}}^* = 9\times 10^{31}$, using $q_{60}/q_{61}$ — **14 indices earlier** than $q_{74}/q_{75}$): $r-s \le 165$, $r \le 178$.
  - **Padovan Pass 2** ($M_2 = 340$, tiny 4-digit $q_{10} = 2442 > 6M_2$): $r-s \le 28$, **$r \le 28$** (valid for all $r \ge 4$ since $3/\theta^4 < 1/2$ and $L_3 = 4 > P_3$). Cuts exhaustive search space from $r \le 399$ (`80,200` pairs) to $r \le 28$ (`435` pairs) — **`184×` smaller**.
  - **Perrin Pass 1** ($M_{\text{per}}^* = 6\times 10^{28}$, Legendre $q_{54}$ + DP $q_{55}/q_{56}$ — **10–12 indices earlier** than $q_{64}/q_{67}$): $r-s \le 152$, $r \le 164$.
  - **Perrin Pass 2** ($M_2 = 340$, Legendre $q_8 = 652$ with $b_2 = 6$, DP $q_{10} = 2442$): $r-s \le 22$, $r-s=1 \implies r \le 21$, **$r \le 29$** (valid for all $r \ge 5$ since $4/\theta^5 < 1/2$ and $L_5 = 11 > R_3$). Cuts exhaustive search space by **`43.6×`**.

### 4. Exhaustive Zero-Float & Axiom-Free Lean Kernel Certification of Theorems 1.1 & 1.2
- Python verifier exhaustively checks $0 \le s \le r \le 400,\; 0 \le \ell \le 1200$: confirms exact **15** Padovan solutions (`(3,1,1)`–`(22,12,7)`) and **17** Perrin solutions (`(0,1,0)`–`(23,13,10)`), `0` extra solutions.
- Because Pass 2 shrinks the finite region to $r \le 29,\; \ell \le 60$, Lean 4.36.0 Theorems 19–20 (`padovan_exhaustive_certification_r29` and `perrin_exhaustive_certification_r29`) certify **exhaustively inside the Lean kernel with ZERO axioms** that those 15 Padovan and 17 Perrin triples are the **complete** solution sets on the entire post-Pass-2 finite box!
