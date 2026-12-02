# Sweep #420 — `arXiv:2611.39389` (Padovan & Perrin Numbers as Sums of Two Lucas Numbers)

- **Contrib:** #403 | **OPP:** `OPP-2026-12-02-449` | **LEM:** `LEM-2026-12-02-14728`
- **Authors:** O. Salah, A. Elsonbaty, M. Anwar & M. A. Seoud (`math.NT`)
- **Contribution:** `contributions/2026-12-02_padovan_perrin_lucas_sharp/`
- **Headline Improvements:**
  - Exact $\mathbb{Q}(\alpha)=\mathbb{Q}[x]/(x^3-x-1)$ algebra: $a=(3+\alpha+7\alpha^2)/23$, $23a^3-23a^2+6a-1=0$, trace Binet $\mathrm{Tr}(a\alpha^\ell)=P_\ell$, Lemma 2.1(iii) extended to $\ell\ge 0$.
  - **Matveev constant crush:** $>465\times$ on $\Lambda_1$, $>416{,}666\times$ on $\Lambda_2$ ($M_{\mathrm{pad}}^*=9\times 10^{31}$ vs $6\times 10^{37}$), $>675\times$ on $\Lambda_3$, $>580{,}645\times$ on $\Lambda_4$ ($M_{\mathrm{per}}^*=6\times 10^{28}$ vs $4.78\times 10^{34}$).
  - **100-digit zero-float CF & Two-Pass Reduction:** audited paper's `cf[0..65]`, `q_63..q_75`, exact 8 exceptions `{6,18,36,70,82,97,114,162}` (`k=76`), and `w=56`; Pass 1 (`q_60/61`, `q_54/55`) + Pass 2 (`M_2=340`, `q_8=652`, `q_10=2442`) crush final bounds to **$r\le 28$** (Padovan, `184x` search cut) and **$r\le 29$** (Perrin, `43.6x` cut).
  - **Verification:** `verify_padovan_perrin_lucas_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `fb91ea8eea28ba1d6f6346f2c393845ec3feb73c6dd82aead150015257f731f7`) + `PadovanPerrinLucasSharp.lean` (`20/20` Lean 4.36.0 theorems, `3.92s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `11` axiom-free including kernel-exhaustive certification of all 15 Padovan & 17 Perrin solutions on $r\le 29, \ell\le 60$!).
