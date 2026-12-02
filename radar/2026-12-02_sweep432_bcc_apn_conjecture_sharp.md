# Sweep #432 — `arXiv:2612.01066` (APN Property of $x^{2^t-1}$ over $\mathbb{F}_{2^n}$ — BCC Conjecture)

- **Contrib:** #415 | **OPP:** `OPP-2026-12-02-461` | **LEM:** `LEM-2026-12-02-14730`
- **Authors:** Kaimin Cheng & Jie Hu (`math.NT`)
- **Contribution:** `contributions/2026-12-02_bcc_apn_conjecture_sharp/`
- **Headline Improvements:**
  - **Reflection-coupled semiprime sharpening (Theorem 6.1):** coupling $t\mapsto n-t+1$ ($A\leftrightarrow B, C\leftrightarrow C$) with sign-aware $L(w)$ bounds ($14q+8p$, $14q+10p$, **$22q+2p$** — `10x` tighter in $p$!) and per-type `prop:lift` eliminates **ALL semiprimes with $p\ge 29$** (down from $p\ge 43$), cuts $p\ge 23$ from `109` pairs (`327` cases) to **only `10` cases** ($p=23, q\le 67$), drops the global composite ceiling from **`24,244` to `15,409`** (`19*811`, `-36.4%`), and cuts normalized semiprime cases from `2,745` to `1,304` (`-52.5%`).
  - **Reflection-coupled prime-power sharpening (Prop. 6.6 / Table 1):** reflecting $v<0\mapsto -v>0$ crushes type-$C$ cost from $18m+33(p-1)$ to $18m+15(p-1)$, tightening $(p-18)p^{e-1}>21p+1$ and **eliminating $41^2, 43^2, 47^2$** from Table 1 (plus $n=9q$ types $A,B$ cut to $q\le 47$).
  - **Verification:** `verify_bcc_apn_conjecture_sharp.py` (`python -W error`, 0 floats, exact $\mathbb{F}_{2^n}$ $M(n,t)$ for $n=3,5,7,9,11$, `OVERALL: ALL PASS`, SHA-256 `355baaf3361463f4be04f067985f719116350a2d5fdf2bd117f7bfd3f5131ae3`) + `BccApnConjectureSharp.lean` (`20/20` Lean 4.36.0 theorems, `3.33s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, incl. kernel-certified 3-frames in $\mathbb{F}_{2^7}$ and $\mathbb{F}_{2^9}$!).
