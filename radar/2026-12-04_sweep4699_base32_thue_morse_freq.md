# Sweep #4699 — Base-`3/2` Thue–Morse Symbol Frequencies, Sharp Spectral Contraction & Unconditional `|w|<=2` Cases of `(C_4)` (`arXiv:2602.21895`, Cycle #325)

- **Date:** 2026-12-04
- **Authors & Paper:** Julien Cassaigne, Bastián Espinoza, Michel Rigo & Manon Stipulanti, *Symbol frequencies in the Thue--Morse word in base 3/2 and related conjectures*, `arXiv:2602.21895` (`math.CO` / `math.NT` / `math.DS` / `math.CA`)
- **Contribution:** [#4597 — `contributions/2026-12-04_base32_thue_morse_freq/NOTE.md`](../contributions/2026-12-04_base32_thue_morse_freq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4723` | **Lemma ID:** `LEM-2026-12-04-333315685`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float verifier `OVERALL: ALL PASS` (`13890 ms`, SHA-256 `198e359314087aad35879dd280e41ecf885159a25fcb76cec6438514e9baaec3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Unconditional Resolution of Conjecture `(C_4)` for all $|w|\le 2$ in $\mathbf{t}_{3/2}$ and Dekking's $\mathbf{t}'$ (`T12`–`T16`):** Since $|w|_{01} - |w|_{10} \in \{-1,0,1\}$ and $|w|_{01} + |w|_{10} = |\Delta(w)|_1$ on every binary prefix, combining `Theorem 1` ($\freq({\tt 0})=1/2$) with the regular `(9,4)`-Toeplitz density $\freq_\Delta({\tt 1})=2/5$ (`Prop 9`, `T1`–`T4`) unconditionally proves exact length-$2$ frequencies `(3/10, 1/5, 1/5, 3/10)` in $\mathbf{t}_{3/2}$ and `(1/10, 2/5, 2/5, 1/10)` in $\mathbf{t}' = \varphi(\mathbf{t}_{3/2})$.
2. **Sharp Spectral Contraction Refinement (`Section 3.3`, `T5`–`T11`):** Exact Laurent multiplier `(1,-1,+1)*(1,-1,+1)` autocorrelation gives $\frac{4}{81}(9+2u-4(2u^2-1)) = \frac{4}{81}(\frac{105}{8} - 8(u-\frac{1}{8})^2)$, tightening the paper's $\|\zeta_2\|_\infty \le \frac{20}{27}$ bound to exact **`35/54 < 20/27 < 1`**.
3. **Table 1 & Line 1413 Errata Catches (`T17`–`T20`):** Repaired Table 1 digit typos $n=23$ (`2120021 -> 2120201`) and $n=24$ (`2120020 -> 2120220`), plus Lemma 18 line 1413 index display (`2m -> 2m+1 ≡ 2q_n k - q_n (mod 2^{n+1})`), while confirming `(eq:des_rec)` exhaustively across `620` checks.
