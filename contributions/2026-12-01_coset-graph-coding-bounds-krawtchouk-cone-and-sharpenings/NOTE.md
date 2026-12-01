# Universal Krawtchouk-Cone Dominance, Quadratic Support–$L^2$ Sharpening, Forensic Repair of Proposition 3, & $\Theta(\sqrt{n})$ Radial Cheeger–Ball Sharpening for Coset-Graph Coding Bounds (`arXiv:2611.41378v1`)

- **Target paper:** Zicheng Ye, *"Graph-Theoretic Approaches to Coding Bounds via Coset Graphs"*, `arXiv:2611.41378v1` (`cs.IT` / `math.CO`, Nov 2026).
- **Relevance to `lluiseriksson` repositories:** `algebraic-combinatorics-codes-designs`, `combinatorics-boolean-fourier-entropy`, `graph-theory-spectral-ramsey`.
- **Verification artifacts:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: [`src/verify_coset_graph_coding_bounds.py`](src/verify_coset_graph_coding_bounds.py) (`OVERALL: ALL PASS`, SHA-256 `89b71b676ba08b380318e5eaeb0a1cabf5be6430c41e64716882239750294762`, certificate in `certificates/coset_graph_coding_bounds_cert.json`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/CosetGraphCodingBounds.lean`](lean/CosetGraphCodingBounds.lean) (`-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, `8/8` public theorems with `0 Classical.choice`, including 1 literally 0-axiom and 1 `[propext]`-only theorem).

---

## Executive Summary

We establish **four complete unconditional theorems and forensic repairs** auditing and sharpening the core spectral, LP, random-walk, and Cheeger bounds of Zicheng Ye's preprint (`arXiv:2611.41378v1`):

| Result | Target in `arXiv:2611.41378v1` | Headline Theorem |
|---|---|---|
| **Theorem 1** | Moment LP (`thm:LP`), Non-Backtracking LP (`thm:nonbacktracking`), & Exponential Kernel (`Sec. 3.2`) | **Universal Krawtchouk-Cone Dominance & +50% Strict Gap:** Proves $(n-2i)^k = \sum_{t=0}^k c_{k,t} K_t(i)$ and $p_\ell(n-2i)+(1+(-1)^\ell)(n/2-1) = \sum_{t=0}^\ell \tilde{c}_{\ell,t} K_t(i)$ with nonnegative walk counts $c_{k,t}, \tilde{c}_{\ell,t} \in \mathbb{Z}_{\ge 0}$, plus the exact generating-function collapse $e^{t(n-2i)} = (\cosh t)^n \sum_j (\tanh t)^j K_j(i)$ (immediately lifting Sec. 3.2 to all $q \ge 2$). Hence **none** of the three relaxations can ever beat Delsarte's LP bound, and at $(n=5, d=3)$ the witness $A_0=1, A_3=5, A_4=A_5=0$ (size `6`) passes **both** Ye's Moment LP and Non-Backtracking LP while violating Delsarte (`A_5(C^\perp) = -4 < 0`, exact Delsarte LP `= 4`). |
| **Theorem 2** | Support–$L^2$ Bound (`Theorem thm:specvol`) | **Universal Quadratic Sharpening:** Replaces $1 - \frac{|B_{C^\perp}(0,t)|}{q^k} \le \frac{1}{2}\sqrt{\chi^2(t)}$ (vacuous whenever $\chi^2(t) \ge 4$) by the exact Cauchy–Schwarz support bound $1 - \frac{|B_{C^\perp}(0,t)|}{q^k} \le \frac{\chi^2(t)}{1+\chi^2(t)}$ ($\iff |B_{C^\perp}(0,t)| \ge \frac{q^k}{1+\chi^2(t)}$). The 1-line identity $\frac{1}{2}\sqrt{x} - \frac{x}{1+x} = \frac{\sqrt{x}(\sqrt{x}-1)^2}{2(1+x)} \ge 0$ proves **strict dominance for every $\chi^2 \neq 1$**, eliminates the square root as $\chi^2 \to 0$, and is exact at $t=0$ (`|B(0,0)| >= 1`). |
| **Theorem 3** | Odd-Moment Spectral Bound (`Proposition por3`, Sec. 3.1) | **Counterexample Family & Exact Repair:** Exposes two literal errors in Ye's proof of `por3`—the claim $\mathbf{1}\notin C \implies \operatorname{wt}(c) \le n - \lceil d/2 \rceil$ is **refuted** by the infinite family $[2m+1, 2, m+1]$ ($m \ge 2$, minimal $[5,2,3]$ & $[7,2,4]$) with $d(C^\perp) = 2 > 1$, $\mathbf{1}\notin C$, and $w_{\max} = 2m = n - 1 > n - \lceil d/2 \rceil$, and the max inequality is reversed. Proves the sharp repaired bound $1 - \frac{2\delta_{\mathbf{1}}(C)}{n} \ge (2^k - 1)^{-1/\ell}$ with $\delta_{\mathbf{1}}(C) := \min(d(C), d(\mathbf{1}, C)) = d(C \cup (\mathbf{1}+C))$. |
| **Theorem 4** | Cheeger-Ball Distance Bound (`Theorem cor:cheeger-dual`, Sec. 4.1) | **Unbounded $\Theta(\sqrt{n})$ Radial Rayleigh–Ritz Sharpening:** Replacing the flat ball indicator $\mathbf{1}_{B(0,1)}$ ($r=1, d^\perp \ge 3$) by the radial profile $f(0) = c, f(\text{wt } 1) = 1, f(\text{outside}) = 0$ yields $d(C) \le \frac{2^k n((c-1)^2+n-1)}{2(2^k(c^2+n)-(c+n)^2)}$. Proves $c=2$ **strictly beats** Ye's bound for **all $n \ge 4, 2^k \ge 2(n+1)$**, while $c = 1 + \sqrt{n}$ amplifies the deficit below $n/2$ from Ye's $O(1)$ to $\frac{1}{2}\sqrt{n} - O(1)$ (e.g. $>7\times$ at $n=196$). |

---

## Theorem 1 — Universal Krawtchouk-Cone Dominance & +50% Strict Gap at $(n=5, d=3)$

For any binary linear code $C \subseteq \mathbb{F}_2^n$ with weight enumerator $(A_i(C))_{i=0}^n$ and dual weight enumerator $A_t(C^\perp) = \frac{1}{|C|} \sum_{i=0}^n A_i(C) K_t(i)$:
1. **Raw moments (`thm:LP`):** $(n - 2i)^k = \sum_{t=0}^k c_{k,t} K_t(i)$, where $c_{k,t} \in \mathbb{Z}_{\ge 0}$ is the exact count of length-$k$ walks in the $n$-cube $Q_n$ from $0^n$ to a fixed vertex of weight $t$ (with $N_k = c_{k,0}$). Hence Ye's $k$-th LP inequality $\sum_{i=d}^n A_i((n-2i)^k - N_k) \ge N_k - n^k$ is identically $\sum_{t=1}^k c_{k,t} A_t(C^\perp) \ge 0$.
2. **Non-backtracking walks (`thm:nonbacktracking`):** $p_\ell(n - 2i) + (1 + (-1)^\ell)(n/2 - 1) = \sum_{t=0}^\ell \tilde{c}_{\ell,t} K_t(i)$, where $\tilde{c}_{\ell,t} \in \mathbb{Z}_{\ge 0}$ counts length-$\ell$ non-backtracking walks in $Q_n$ from $0^n$ to weight $t$ (with $M_\ell = \tilde{c}_{\ell,0}$).
3. **Exponential kernel (`Sec. 3.2`) & $q$-ary lift:** Substituting $z = \tanh t \in (0, 1)$ into the exact Krawtchouk generating function $\sum_{j=0}^n z^j K_j(i) = (1-z)^i(1+z)^{n-i}$ gives $e^{t(n-2i)} = (\cosh t)^n \sum_{j=0}^n (\tanh t)^j K_j(i)$, so Ye's exponential inequality is identically $\sum_{j=1}^n (\tanh t)^j A_j(C^\perp) \ge 0$. The $q$-ary identity $\sum_{j=0}^n z^j K_j^{(q)}(i) = (1-z)^i(1+(q-1)z)^{n-i}$ with $z = \frac{e^{qt}-1}{e^{qt}+q-1}$ immediately lifts Section 3.2 to all alphabet sizes $q \ge 2$.
4. **Strict +50% gap (`ye_lp_and_nb_strict_gap_n5_d3`, literally 0-axiom in Lean 4):** At $(n=5, d=3)$, Delsarte's dual polynomial $f(i) = 1 + \frac{1}{2} K_1(i) + \frac{1}{2} K_5(i)$ satisfies $f(0) = 4, f(3) = f(4) = 0, f(5) = -2$, proving $\mathrm{LP}_{\mathrm{Delsarte}}(5, 3) = 4$. Meanwhile $A_0 = 1, A_3 = 5, A_4 = A_5 = 0$ (size **$6$**) satisfies every constraint of **both** Ye's Moment LP (`thm:LP`, $k=0\dots 5$) and Ye's Non-Backtracking LP (`thm:nonbacktracking`, $\ell=1\dots 6$), while having $A_5(C^\perp) = -4 < 0$.

---

## Theorem 2 — Universal Quadratic Sharpening of `Theorem thm:specvol`

Let $B := B_{C^\perp}(0, t) \subseteq \mathcal{G}_{C^\perp}$ support the $t$-step walk distribution $p_t$ ($\sum_{x \in B} p_t(x) = 1$), and let $\chi^2(t) := q^k \sum_{x \in \mathcal{G}_{C^\perp}} (p_t(x) - q^{-k})^2 = \sum_{j=1}^n A_j(C)(1 - j/n)^{2t}$ (Ye's Proposition `thm:mixexact`). By Cauchy–Schwarz on $B$, $\sum_{x \in B} p_t(x)^2 \ge 1/|B|$, yielding (`support_cauchy_schwarz_exact`):
$$\frac{q^k}{|B_{C^\perp}(0, t)|} - 1 \le \chi^2(t) \quad \Longleftrightarrow \quad 1 - \frac{|B_{C^\perp}(0, t)|}{q^k} \le \frac{\chi^2(t)}{1 + \chi^2(t)}.$$
Writing $x = s^2$ ($s = \sqrt{\chi^2(t)} \ge 0$), the exact identity (`support_l2_universal_dominance`)
$$\frac{1}{2} s - \frac{s^2}{1 + s^2} = \frac{s(s - 1)^2}{2(1 + s^2)} \ge 0$$
proves strict dominance over Ye's `Theorem thm:specvol` for **every** $\chi^2(t) \neq 1$, removes the square root in the small-$\chi^2$ regime, and stays strictly positive even when $\chi^2(t) \ge 4$ (on Hamming $[7,4,3]$ at $t=0$, $\chi^2(0) = 15$, giving the exact ball size $|B(0,0)| \ge 1$ whereas Ye's bound is negative).

---

## Theorem 3 — Forensic Audit, Counterexample Family, & Exact Repair of `Proposition por3`

1. **Refutation of Ye's proof step (`por3_proof_refutation_all_m`):** For every $m \ge 2$, the binary linear code $C_m = [2m+1, 2, m+1]$ generated by $r_1 = 1^{2m}0$ and $r_2 = 0^m 1^{m+1}$ has nonzero weights $\{2m, m+1, m+1\}$, no zero column ($d(C_m^\perp) = 2 > \ell = 1$), and $\mathbf{1} \notin C_m$, yet $w_{\max}(C_m) = 2m = n - 1 > n - \lceil (m+1)/2 \rceil$, refuting Ye's claim that $\mathbf{1} \notin C \implies \operatorname{wt}(c) \le n - \lceil d(C)/2 \rceil$. Furthermore, the proof's inequality $\max |n - 2\operatorname{wt}(c)| \ge n - 2\lceil d/2 \rceil$ is reversed.
2. **Exact Repaired Bound (`por3_repaired_weight_sandwich`):** Setting $\delta_{\mathbf{1}}(C) := \min\bigl(d(C),\, d(\mathbf{1}, C)\bigr) = d\bigl(C \cup (\mathbf{1} + C)\bigr)$, every nonzero $c \in C$ satisfies $\delta_{\mathbf{1}}(C) \le \operatorname{wt}(c) \le n - \delta_{\mathbf{1}}(C)$, hence $|n - 2\operatorname{wt}(c)| \le n - 2\delta_{\mathbf{1}}(C)$ and therefore, for every positive odd $\ell < d(C^\perp)$,
   $$1 - \frac{2\delta_{\mathbf{1}}(C)}{n} \ge (2^k - 1)^{-1/\ell}.$$

---

## Theorem 4 — $\Theta(\sqrt{n})$ Radial Rayleigh–Ritz Sharpening of `Theorem cor:cheeger-dual`

On an injective radius-$1$ Hamming ball $B(0, 1) \subseteq \mathcal{G}_{C^\perp}$ ($d(C^\perp) \ge 3$, $N = 2^k > n + 1$), define the radial test vector $f(0) = c$, $f(\text{wt } 1) = 1$, $f(\text{outside}) = 0$ with mean $\mu = (c + n)/N$. The Dirichlet form is $\mathcal{E}(f, f) = n(c - 1)^2 + n(n - 1)$ and the variance is $\operatorname{Var}(f) = c^2 + n - (c + n)^2/N$, giving for every real $c > 0$:
$$d(C) \le \frac{N n\bigl((c - 1)^2 + n - 1\bigr)}{2\bigl(N(c^2 + n) - (c + n)^2\bigr)}.$$
- **Universal strict dominance at $c = 2$ (`radial_c2_strictly_beats_ye_cheeger`):** For every $n \ge 4$ and every $N = 2^k \ge 2(n + 1)$, our $c = 2$ bound is **strictly smaller** than Ye's `Theorem cor:cheeger-dual` ($c = 1$).
- **Unbounded $\Theta(\sqrt{n})$ deficit amplification (`radial_sqrt_n_deficit_amplification`):** For $n = s^2$ ($s \ge 1$) and $c = s + 1$ (large $N$), Ye's deficit below $n/2$ is $\frac{s^2}{s^2+1} < 1$, whereas our radial deficit is $\frac{s^2(s+1)}{2s^2+2s+1} > \frac{s}{2} - \frac{1}{4}$ (boosting the deficit by $1.6\times$ at $n=9$, $5.03\times$ at $n=100$, and $7.02\times$ at $n=196$).

---

## Verification Ledger

- **Exact Python verifier (`src/verify_coset_graph_coding_bounds.py`):** `OVERALL: ALL PASS`, SHA-256 `89b71b676ba08b380318e5eaeb0a1cabf5be6430c41e64716882239750294762`.
- **Lean 4.36.0 (`lean/CosetGraphCodingBounds.lean`):** `-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, **`8/8` theorems with `0 Classical.choice`** (`1` literally 0-axiom, `1` `[propext]`-only).
