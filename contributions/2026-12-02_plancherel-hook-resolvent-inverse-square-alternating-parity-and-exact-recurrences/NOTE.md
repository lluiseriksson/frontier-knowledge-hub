# Universal Plancherel Hook-Length Resolvent, Exact Finite-Sum Inverse-Square Bridge, Catalan-Free Half-Integer Resolvent & Order-3 Alternating Hook-Parity Oscillations (`arXiv:2611.40999`)

- **Target paper:** Guo-Niu Han & Huan Xiong, *Distinct parts of Plancherel random partitions: exact formulas and complete asymptotic expansions*, `arXiv:2611.40999v1` (2026-11-30).
- **Author:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave M).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions

Han & Xiong (`arXiv:2611.40999`) derived exact Catalan-number formulas, linear recurrences, and complete asymptotic expansions for $F_n^{(h)} = \mathbb{E}[\#\{\square \in \lambda_{(n)}^{(2)} : h_\square = h\}]$, established an exact finite bridge between $F_n = F_n^{(1)}$ and the hook-length sum $u_n = \mathbb{E}[\sum_\square h_\square]$, proved $\limsup \mathbb{E}[d(\lambda_{(n)}^{(\beta)})]/\sqrt{n} \le 4/\pi$, and posed `Conjectures 6.2–6.3` on $c(\beta)$.

We extend their Newton-interpolation framework in five directions:

1. **Universal Plancherel Hook-Length Resolvent & All Negative Even Hook-Power Sums (Theorem 1):**
   For every $n \ge 1$ and every $z \in \mathbb{C} \setminus \{1^2, 2^2, \dots, n^2\}$, the exact Lagrange divided difference $g_z[1^2, \dots, m^2] = (-1)^{m-1}/\prod_{j=1}^m(j^2 - z)$ applied to Okada–Panova's evaluation (`Lemma 3.2`) yields
   $$R_n(z) := \mathbb{E}\left[\sum_{\square \in \lambda_{(n)}^{(2)}} \frac{1}{h_\square^2 - z}\right] = \sum_{m=1}^n (-1)^{m-1} \binom{n}{m} \frac{\Lambda_{m-1}}{\prod_{j=1}^m (j^2 - z)}.$$
   Expanding around $z = 0$ gives the universal closed form for **every negative even hook-power sum** ($r \ge 0$):
   $$\mathbb{E}\left[\sum_{\square \in \lambda_{(n)}^{(2)}} \frac{1}{h_\square^{2r+2}}\right] = \sum_{m=1}^n (-1)^{m-1} \binom{n}{m} \frac{m+1}{2m}\frac{C_{m-1} C_m}{m!}\, h_r\bigl(1^{-2}, 2^{-2}, \dots, m^{-2}\bigr),$$
   where $h_r$ is the $r$-th complete homogeneous symmetric polynomial ($h_0 = 1$, $h_1 = H_m^{(2)} = \sum_{j=1}^m j^{-2}$).

2. **Exact Finite-Sum Bridge, 5th-Order Recurrence & Complete Asymptotics for $W_n = \mathbb{E}[\sum_\square h_\square^{-2}]$ (Theorem 2):**
   Since the binomial-transform ratio is $w_m/a_m = (m+1)/(2m) = \frac{1}{2} + \frac{1}{2m}$, we obtain the **exact finite-sum identity** valid for every $n \ge 1$:
   $$W_n = \frac{1}{2} F_n + \frac{1}{2} \sum_{k=1}^n \frac{F_k}{k}, \qquad 2n(W_n - W_{n-1}) = (n + 1) F_n - n F_{n-1}.$$
   Consequently:
   - $W_n$ satisfies an exact **5th-order inhomogeneous linear recurrence** with leading $(n+5)^4$, trailing $-(n+1)(n+2)(n+3)(n+4)$, RHS $= 1$, and **identically vanishing coefficient sum** $\sum_{i=0}^5 w_i(n) \equiv 0$, forcing the exact $-\frac{1}{4}\log n$ subleading term;
   - Inserting Han & Xiong's `Theorem B` immediately transfers the full asymptotic expansion to $W_n$:
     $$W_n = \frac{16}{\pi^2}\sqrt{n} - \frac{1}{4}\log n + C_W + O\bigl(n^{-1/2}\log n\bigr),$$
     with leading constant $\frac{16}{\pi^2} = \sum_{h=1}^\infty \frac{32}{(4h^2-1)\pi^2}$ and exact oscillatory term $-\frac{e^8\cos(8\sqrt{n}+\pi/4)}{1024\pi^{3/2} n^{7/4}}$ (exactly half that of $F_n$).

3. **Catalan-Free Half-Integer Resolvent $R_n(1/4) = \mathbb{E}[\sum_\square \frac{4}{4h_\square^2 - 1}]$ (Theorem 3):**
   At $z = 1/4$, every Catalan and double-factorial factor cancels identically:
   $$R_n(1/4) = \sum_{m=1}^n (-1)^{m-1}\binom{n}{m}\frac{4\cdot 16^{m-1}}{m!\,m(4m^2 - 1)} = \frac{1}{4}\int_0^1\left(\frac{1}{2t^{3/2}} + \frac{1}{2t^{1/2}} - \frac{1}{t}\right)\bigl(1 - L_n(16t)\bigr)\,dt.$$
   - $R_n(1/4)$ satisfies an exact **4th-order inhomogeneous recurrence** with leading $(n+4)^2(2n+9)$, trailing $2(n+1)(n+2)(n+3)$, RHS $= 4$, and identically vanishing coefficient sum $\sum_{i=0}^4 s_i(n) \equiv 0$.
   - The elementary 1D Laguerre integral yields the $\pi$-free **exact rational leading constant `2`** (matching $\sum_{h=1}^\infty \frac{128 h^2}{(4h^2-1)^2\pi^2} = 2$) and exact cancellation of $\pm\frac{1}{4}$:
     $$R_n(1/4) = 2\sqrt{n} - \frac{1}{4}\log n - \frac{\gamma}{2} - \log 2 + O\bigl(n^{-1/2}\bigr).$$

4. **Alternating Hook-Parity Expectation $\Delta_n = \mathbb{E}[\sum_\square (-1)^{h_\square - 1}]$: Monomial Zeilberger Certificate, Zero-Log Algebraic Series & Exact $O(n^{-1})$ Oscillation (Theorem 4):**
   Using the exact central-binomial second moment $\sum_{h=1}^m 2h^2\binom{2m}{m-h} = m\cdot 2^{2m-1}$, one Catalan factor disappears completely:
   $$\Delta_n = \sum_{m=1}^n (-1)^{m-1}\binom{n}{m}\frac{4^{m-1} C_{m-1}}{m!} = \frac{1}{8\pi}\int_0^4 \frac{w(x)}{x}\bigl(1 - L_n(4x)\bigr)\,dx.$$
   - $\Delta_n$ satisfies an exact **3rd-order inhomogeneous recurrence** $\mathcal{L}_\Delta[\Delta](n) = 1$, where
     $$\mathcal{L}_\Delta = (n+3)^2 \Delta^3 + (19n+32)\Delta^2 + (16n+17)\Delta - 8,$$
     proved universally by the **1-term monomial Zeilberger certificate** $G_\Delta(n, m) = -\frac{m^3}{n+3} T_\Delta(n+3, m)$ (formally proved for all $n, m \in \mathbb{Z}$ in Lean!).
   - Because $\sum_{i=0}^3 q_i(n) \equiv -8$ and the indicial polynomial $16\theta - 8 = 0$ has the unique root $\theta = \frac{1}{2}$, the non-oscillatory part has **zero logarithms to all orders**:
     $$\Delta_n^{\mathrm{alg}} = \frac{2}{\pi}\left(n^{1/2} + \frac{17}{128}n^{-1/2} + \frac{159}{32768}n^{-3/2} - \frac{13831}{4194304}n^{-5/2} + \cdots\right) - \frac{1}{8}.$$
   - Applying Fejér's Laguerre asymptotic near $x = 4$ with $\Gamma(3/2) = \sqrt{\pi}/2$ gives the **exact $O(n^{-1})$ pure-cosine oscillation**
     $$\Delta_n^{\mathrm{osc}} = +\frac{e^8}{256\pi\,n}\cos\bigl(8\sqrt{n}\bigr) + O\bigl(n^{-3/2}\bigr),$$
     which is a full $n^{+3/4}$ larger than $F_n$'s $O(n^{-7/4})$ oscillation and directly explains the prominent finite-$n$ oscillations of $\Delta_n$ (`1, 0, 7/3, 0, 23/15, 32/15, ...`).

5. **Exact Finite-$n$ $\beta$-Plancherel Monotonicity & Durfee Certificates (`Conjecture 6.2` Evidence):**
   Using the exponential-family covariance identity $\frac{d}{d\beta}\mathbb{E}[d(\lambda_{(n)}^{(\beta)})] = \operatorname{Cov}_{\mathbb{P}_n^{(\beta)}}(d, \log f_\lambda)$, we verify exact rational strict monotonicity across $\beta \in \{0, 1, 2, 3, 4, 6, 8, 12\}$ for all $n = 3..11$ (matching Gelfand involution counts at $\beta = 1$ and $F_n$ at $\beta = 2$) alongside the exact Durfee inequality $d(\lambda) \le 2D(\lambda)$ on every partition.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_plancherel_hook_resolvent_sharp.py` (`python -W error`, AST zero-float audit `0/0/0`).
- **Lean 4.36.0 formalization:** `lean/PlancherelHookResolventSharp.lean` (`lean -DwarningAsError=true`, `7/7` headline theorems with `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free kernel certificates).
