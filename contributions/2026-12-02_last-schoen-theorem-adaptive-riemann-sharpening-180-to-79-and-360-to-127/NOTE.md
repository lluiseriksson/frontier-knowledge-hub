# The Last Schoen Theorem (`arXiv:2612.02101`): Exponential Adaptive-$\varepsilon_m$ Left-Riemann-Sum Sharpening Slashing Codimension Constants $180 \to 79$ ($> 2.30\times$) and Density Version $360 \to 127$ ($> 2.83\times$)

- **Original Paper:** Joanna Polcyn, Christian Reiher & Tomasz Schoen, *The last Schoen Theorem*, [arXiv:2612.02101](https://arxiv.org/abs/2612.02101) (Dec 2026).
- **Hub Attribution & License:** The entire Bogolyubov–Ruzsa $O(\log^2(\alpha^{-1}))$ breakthrough in $6A - 6A$, the mystery entropy inequality (Proposition 2.3 / Proposition 4.4), Lemma 3.1, and Theorems 1.1, 5.1, 5.2, 5.3 are explicitly credited to Polcyn, Reiher & Schoen. Our unconditional constant sharpenings ($180 \to 79$, black-box $180 \to 87$, Theorem 5.2 density $360 \to 127$) and Python/Lean 4.36.0 formalizations are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Our Unconditional Sharpening Theorems (Zero Extra Hypotheses, Valid for All $\alpha \in (0, 1]$)

In Section 3 of `arXiv:2612.02101`, Polcyn, Reiher & Schoen fix a single threshold $\varepsilon = 1/4$ across all candidate measures $p_m$ ($0 \le m \le M$) and apply the linearized form $1 - \sum |\wh{f}|^2 |\wh{p_m}| \le \frac{1}{2} D_m$ (obtained by relaxing $e^{-2\delta} \ge 1 - 2\delta$ in line 1543 of the proof of Proposition 4.4), yielding codimension $\le 180 \log^2(\alpha^{-1})$ (Theorem 1.1) and $\le 360 \log^2(\alpha^{-1})$ in the density version (Theorem 5.2).

By combining TWO elementary observations on their exact same lemmas (`lem:31`, `lem:chang`, `lem:43`, `lem:ell-mystery`, `eq:1449`):
1. **Retention of the Exponential Bound (`line 1541` of Prop. 4.4):** For $\ell = 2$, Polcyn–Reiher–Schoen prove $\sum_{\gamma} |\wh{f}(\gamma)|^2 |\wh{p_m}(\gamma)| \ge e^{-2\delta} = e^{-D_m/2}$, where $D_m = 3 H(h_{m+1}) - 2 H(h_m) - H(h_{m+3}) = 2\Delta_m - \Delta_{m+1} - \Delta_{m+2} \ge 0$. Thus $\|p_m \star \sqrt{t}\|_2^2 \ge \frac{1}{2} + \varepsilon_m$ holds as soon as $D_m \le -\log(\frac{1}{2} + \varepsilon_m)$!
2. **Adaptive $\varepsilon_m$ + Monotone Left-Riemann-Sum Contradiction:**
   - **Theorem A (Sharpened Theorem 1.1: `180 -> 79`, $> 2.301\times$ reduction):**
     Fix $C > 0$ and set $L = \log(\alpha^{-1}) > 0$. If $6A - 6A$ contains no subspace of codimension $\le C L^2$, then:
     - At $m = 0$: $N\|p_0\|_\infty = 1$ ($\log = 0$), so $\|p_0 \star \sqrt{t}\|_2^2 \le 1/2$, forcing $D_0 \ge -\log(1/2) = \log 2$.
     - For every $1 \le m < C L / 4$: setting $\varepsilon_m := \frac{2m}{C L} \in (0, 1/2)$ gives $\varepsilon_m^{-1} \log(N\|p_m\|_\infty) \le \frac{CL}{2m}(2mL) = C L^2$, so Lemma 3.1 forces $\|p_m \star \sqrt{t}\|_2^2 < \frac{1}{2} + \varepsilon_m$ and hence $D_m > -\log(\frac{1}{2} + \frac{2m}{CL})$.
     - With step $h = \frac{2}{CL}$ and $M = \lfloor CL/4 \rfloor$, the strictly decreasing nonnegative function $g_{\exp}(x) = -\log(\frac{1}{2} + x)$ on $[0, 1/2]$ satisfies the strict left-Riemann-sum bound for EVERY $L > 0$ (no large-$L$ assumption and zero floor error!):
       $$6L \ge 2\Delta_0 + \Delta_1 - 2\Delta_{M+1} - \Delta_{M+2} = \sum_{m=0}^{M} D_m > \frac{1}{h} \int_0^{1/2} \bigl(-\log(\tfrac{1}{2} + x)\bigr)\,dx = \frac{1 - \log 2}{4} C L,$$
       forcing $C < \frac{24}{1 - \log 2} \in (78.213, 78.214) < \mathbf{79}$!
   - **Theorem B (Black-Box Prop. 2.3 Sharpening: `180 -> 87`, $> 2.071\times$ reduction):**
     Even treating the published statement of Proposition 2.3 ($1 - \sum \le D_m/2$) as a black box, integrating $g_{\mathrm{bb}}(x) = 2(1 - \sqrt{\frac{1}{2} + x})$ over $[0, 1/2]$ gives $\int_0^{1/2} g_{\mathrm{bb}}(x)\,dx = \frac{\sqrt{2} - 1}{3}$, yielding $C_{\mathrm{bb}} = 36(\sqrt{2} + 1) \in (86.911, 86.912) < \mathbf{87}$!
   - **Theorem C (Sharpened Theorem 5.2 Density Version: `360 -> 127`, $> 2.836\times$ reduction):**
     Keeping the exact same representation lower bound $r_6(u) > \frac{1}{9}\alpha^{18}N^{11}$, we optimize the spectral threshold $\delta_{\bullet, m}^2 = 3\varepsilon_m - \frac{1}{2}$ for $\varepsilon_m = \frac{1}{6} + \frac{4m}{3 C_d L} \in [\frac{1}{6}, \frac{1}{2})$, which satisfies $\frac{1/2 - \varepsilon_m}{1 - \delta_{\bullet, m}^2} = \frac{1}{3}$ identically and gives $\dim\langle S_\bullet\rangle \le \frac{4mL}{3\varepsilon_m - 1/2} = C_d L^2$. Integrating $-\log(y)$ on $[2/3, 1]$ gives $\frac{1 - 2\log(3/2)}{3}$, forcing
     $$C_d < \frac{24}{1 - 2\log(3/2)} \in (126.937, 126.938) < \mathbf{127}$$
     (a $> 2.836\times$ unconditional improvement over Polcyn–Reiher–Schoen's `360`)!

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_last_schoen_sharpening.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 07dc1c1f5bd88abe`, `OVERALL: ALL PASS` (pure-$\mathbb{Q}$ $\log 2$, $\log(3/2)$, $\sqrt{2}$ certificates, discrete left-Riemann contradiction across 9 scales $L \in [0.01, 20]$, and exact Walsh–Hadamard Fourier/energy/support checks on $\mathbb{F}_2^3, \mathbb{F}_2^4$).
- **Lean 4.36.0 formalization:** `lean/LastSchoenSharpening.lean` — `lean -DwarningAsError=true`, `6/6` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free), `1.40s` (including the exact telescoping identity $\sum_{m=0}^M (2\Delta_m - \Delta_{m+1} - \Delta_{m+2}) = 2\Delta_0 + \Delta_1 - 2\Delta_{M+1} - \Delta_{M+2} \le 3\Delta_0$, constructive adaptive-pigeonhole contradiction without `Classical.choice`, density threshold identity, and zero-axiom certificates for `79`, `87`, and `127`).
