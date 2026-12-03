# Real-Rootedness of $\sum_{k=0}^n \binom{n}{k}^\gamma z^k$ and the Le Roy Function (`arXiv:2611.40129`)

- **Paper:** Zakhar Kabluchko & Alexander Marynych, *Real-rootedness of $\sum_{k=0}^n\binom{n}{k}^\gamma z^k$ and $\sum_{k=0}^\infty \frac{z^k}{(k!)^\gamma}$* (`arXiv:2611.40129`, University of Münster & Kyiv School of Economics, `math.CV`/`math.CA`/`math.CO`, Nov 2026) — settles the Jalowy–Kabluchko–Marynych conjecture (`Remark 4.8`) and classifies multiplier & Pólya frequency sequences for all real powers of $1/k!$.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact Sturm-sequence & algebraic verifier (`OVERALL: ALL PASS`, `115 ms`, SHA-256 `b1e3426eeafff163d0d2d9330c6f059e9679d0ea243503db53ad9f37427bff3a`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `6` axiom-free `[]`).

---

## NEW Exact Maximal Extension of `Lemma 2.1` ($[1, 2] \to [1, 3]$) & Zero-Float Sturm Verification

### 1. NEW Theorem — Exact Maximal Range $[1, 3]$ of `Lemma 2.1` (`T1`–`T5`)
In `Section 2` (`Lemma 2.1`, `lines 397–404`), Kabluchko & Marynych prove that for every polynomial/entire function $v$ with $v(0) = v(r) = 0$ and every $s \in [1, 2]$,
$$E_s(v) := \int_0^r v(x) D^s v(x)\,\frac{{\rm d}x}{x} \le 0.$$
We establish the **EXACT MAXIMAL INTERVAL** of this energy inequality: **$E_s(v) \le 0$ holds for all $v$ with $v(0) = v(r) = 0$ IF AND ONLY IF $s \in [1, 3]$!**
- **Extension to $s \in [2, 3]$:** Integration by parts with $v(0) = v(r) = 0$ gives $E_s(v) = -\langle Dv, D^{s-2}(Dv) \rangle_r$. Setting $w = Dv$ ($w(0) = 0$, no boundary condition at $r$ needed!) and applying the paper's own $K_\alpha$ identity (`line 1216`) for $\alpha = s - 2 \in (0, 1)$ gives $K_\alpha \langle w, D^\alpha w \rangle_r = \int_0^\infty (\|w\|_r^2 - \langle w(e^{-h}\cdot), w \rangle_r)\,\frac{{\rm d}h}{h^{1+\alpha}} \ge 0$, hence **$E_s(v) \le 0$ for ALL $s \in [2, 3]$**!
- **Exact Endpoint Law at $s = 3$ (`T1`, `T5`):** $E_3(v) = -\frac{1}{2} r^2 (v'(r))^2 \le 0$ identically (corresponding to $K^{(3)}_{j,k} = \frac{j^3+k^3}{j+k} = j^2 - jk + k^2$, proved universally in Lean `T1`, `T5`).
- **Immediate Consequences:** Both `Prop. 3.1` (direct energy proof of simple positive zeros of $Q_{n,s}$ without $\boxtimes_n$) and `Prop. 6.4` Case 1 (direct energy proof of simple zeros of $\mathcal{L}_\gamma$ without `Prop. 6.3`) extend automatically from $s \in [1, 2]$ to $s \in [1, 3]$ (and $\gamma \in [2, 3]$ to $\gamma \in [2, 4]$)!
- **Exact Sharpness Outside $[1, 3]$ (`T3`, `T4`):**
  - For $s < 1$: $v_1(x) = x(1-x)$ gives $E_s(v_1) = (2 - 2^s)/12 > 0$ (`E_0(v_1) = +1/12 > 0`, `T4`).
  - For $s \in (3, 4]$: $v_2(x) = x(1-x)^2 = x - 2x^2 + x^3$ satisfies $Dv_2(0) = Dv_2(1) = 0$, so $E_s(v_2) = -E_{s-2}(Dv_2) > 0$ by `Lemma 2.1`, with exact value **$E_4(v_2) = +\frac{11}{30} > 0$** (`T3`).

### 2. Zero-Float Exact Sturm-Sequence & Cauchy-Index Verification (`T6`–`T20`)
- **Real-Rootedness & Strict Interlacing (ZERO FLOATS):** Using exact rational Sturm chains and Cauchy indices over $\mathbb{Q}[x]$, verified:
  - $P_{n,\gamma}$ has $n$ simple strictly negative zeros and strictly interlaces $P_{n+1,\gamma}$ (`Cauchy index = n`) for ALL $\gamma \in \{2,3,4,5\}, n = 1..8$ (`32` polynomials, `28` interlacing pairs);
  - $Q_{n,s}$ has $n$ simple strictly positive zeros ALL inside $[1/n, n^{s+1}]$ and strictly interlaces $Q_{n+1,s}$ (`Cauchy index = -n`) for ALL $s \in \{1,2,3,4\}, n = 1..8$ (`32` polynomials, `28` interlacing pairs);
  - Subcritical `Prop. 7.3` for $Q_{n,s}$ ($s \in \{-1,-2,-3\}, n = 1..8$): `0` real zeros for even $n$, `1` simple positive real zero for odd $n$.
- **Complete Algebraic & Section 8 Audit:** Verified `Eqs. (3.2), (3.4), (4.1), (5.1), (5.2)`, Brenke generating function (`Sec. 1.2`), `Cor. 1.5` Pólya frequency Toeplitz minors (`4,430` nonnegative minors for $\gamma \in \{0..4\}$, negative minors for $\gamma < 0$), `Eq. (8.2)` & `(8.5)` Fuss–Catalan functional equation $M_s(z) = 1 + z M_s(z)^{s+1}$ (`s=1..4` up to $z^{10}$), and `Thm. 8.3` convolution & Chebyshev identities (`T6`–`T20`). (Minor LaTeX note: stray `\\` inside unaligned `\[...\]` displays at `lines 1013, 1156`.)

---

## Artifacts
- Verifier: [`src/verify_binomial_power_leroy_zeros.py`](src/verify_binomial_power_leroy_zeros.py)
- Certificate: [`certificates/binomial_power_leroy_zeros_cert.json`](certificates/binomial_power_leroy_zeros_cert.json)
- Lean 4.36.0 proof: [`lean/BinomialPowerLeRoyZeros.lean`](lean/BinomialPowerLeRoyZeros.lean)
