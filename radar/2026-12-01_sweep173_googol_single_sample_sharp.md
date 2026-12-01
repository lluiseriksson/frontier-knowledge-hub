# Radar Sweep #173 — Single-Sample Max-Prob Prophet Secretary & Two-Sided Game of Googol (`arXiv:2611.40588`)

- **Date:** 2026-12-01
- **Paper:** Dongchen Li, *"Exact Tightness for Single-Sample Max-Prob Prophet Secretary and the Two-Sided Game of Googol"* (`arXiv:2611.40588`, `cs.DS` / `math.PR`)
- **Contribution:** #170 (`contributions/2026-12-01_googol_single_sample_sharp/`)
- **Opportunity ID:** `OPP-2026-12-01-197`
- **Status:** **RESOLVED & FORMALIZED** (`15/15` zero-float exact-$\mathbb{Q}$ PASS, `9/9` Lean 4.36.0 theorems, `0 Classical.choice`)

## Key Findings & Sharpenings
1. **2× Tighter Superharmonic Potential $H^*(j, r) = \frac{c_j^r}{(2j+1)(r-1)}$** (vs Li's $\frac{c_j^r}{(j+2)(r-1)}$), proved superharmonic for all $j \ge 2, r \ge 2$ by a single quadratic $178 j^2 + 223 j - 116 > 0$.
2. **`4/3×` Tightened Lemma 4.1(d)** ($c_{k-1} - c_k \ge \frac{2 c_{k-1}}{3(k+1)}$ vs $\frac{c_{k-1}}{2(k+1)}$) + **analytic elimination of ALL FOUR boundary interval cases** ($k \in \{4,5,6\}$ left via $2000k^2 - 5827k - 4827 > 0$; $k = 4$ right via $c_1 < 179/250$).
3. **Slashed Step 4A analytic cutoff from $v_0 = 26$ down to $v_0 = 13$** using only 3 terms ($t \in \{1, 2, 3\}$, margin `+3.4875e-3`), cutting total finite numerical verifications by **`60.7%`** (`28 -> 11`) and increasing global minimum base-case margin by **`15,192×`** (`+7.199e-10` at $v=25$ to `+1.094e-5` at $v=12$).
4. **Pure Zero-Float Exact-$\mathbb{Q}$ Certification** replacing NumPy IEEE-754 binary64 intervals (`width 6.95e-28` vs `6.26e-20`, `9.0e7×` tighter).
5. **Exact Goldilocks $\beta$-Window:** Proved $B(3, 1) < 0$ at $\beta = 0.687$ (`-7.01e-5`) and $s \ge 2$ fails at $\beta = 0.74$ (coarse) / $0.755$ (exact), pinning $\beta = 7/10$ near the center of `(0.6876, 0.7400)`.

## Verification
- Verifier: `contributions/2026-12-01_googol_single_sample_sharp/src/verify_googol_single_sample_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `92e0ab929a881adb38e2d2f7a8a2548f3bb3584c961588c1c4f1237f0a7a24c2`)
- Lean 4.36.0: `contributions/2026-12-01_googol_single_sample_sharp/lean/GoogolSingleSampleSharp.lean` (`9/9` thms, `1/9` 0-axiom, `0 Classical.choice`, `4.56s`)
