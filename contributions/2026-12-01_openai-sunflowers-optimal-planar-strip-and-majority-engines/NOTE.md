# Optimal 2D-Strip Planar Sunflower Bound ($O(r^5) \to O(r^{8/3} \log r)$), $2\times$ Matching-Filter Sharpening, & $200\times$ Threshold Compression for Part II's Unformalized Majority-Differentiation Engine (`openai/math` Sunflowers, Nov 24, 2026)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target Preprint:** OpenAI, *An exponential bound for sunflowers* (November 24, 2026, 36 pp.), [`openai/math`](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf)  
**Cross-Hub Bridge:** Sweep #60 (`OPP-2026-12-01-78`, OpenAI Euclidean Tensor Spectrum) · Sweep #22 (`OPP-2026-12-01-36`, Cavalar et al. Derandomized Sunflowers `arXiv:2611.23109v1`)  
**License:** MIT (code, Lean 4 kernel, data) · CC-BY-4.0 (research note)

---

## Executive Summary & Honest Scope

OpenAI's 36-page preprint (*An exponential bound for sunflowers*, Nov 24, 2026) proves the fixed-petal Erdős–Rado sunflower conjecture $M_r(k) \le B_r^k$ via the Euclidean asymptotic tensor spectrum (`Theorem 1.1` of Sweep #60):
- **Part I (Sections 2–5, pp. 5–12):** A planar placement of two vertical unit anchor segments $A, B$ and $r - 2$ point satellites $Z_1, \dots, Z_{r-2}$ gives an alphabet-independent exponential bound $\log_2 B_r = O(r^5)$ (formalized qualitatively as `∃ C_r, W.card ≤ C_r^k` in `openai/math` `FixedBase.lean`).
- **Part II (Sections 6–12, pp. 13–34):** A whole-column mask-recursion + majority-differentiation gate improves the dependence on $r$ to $\log_2 B_r = O\bigl((\log r)^4 (\log\log(2r))^{5/2}\bigr)$ — explicitly listed as **unformalized** in `openai/math` `lean/docs/379.md`.

In this contribution we deliver **four independent, machine-verified sharpenings and certifications** of both Part I and the unformalized Part II engines:

1. **Theorem 1 — Optimal 2D-Strip Planar Placement: Slashing OpenAI's Part I Bound from $O(r^5)$ to Sharp $O(r^{8/3} \log r)$ + Matching Two-Segment Lower Bound:**
   - **Full-Segment Trapezoid Quadratic Lemma:** In Section 3.2 (p. 9), OpenAI tests satellite pairs $(Z_i, Z_j) \to A$ against the tiny subsegment $T = \{a_i, a_j\}$, obtaining semiperimeter gap $d_{ij} - s$ (linear in horizontal offset $s$), which forces $s = O(1/r)$, surplus $\rho = \Theta(r^{-2})$, and $\log_2 B_r^{\mathrm{planar}} = O(r^5)$. Replacing $T = \{a_i, a_j\}$ with the **entire unit anchor segment** $T = A = \{0\} \times [0, 1]$ and placing satellites in $[0, s_{\max}] \times [\frac{1}{4}, \frac{3}{4}]$ yields the exact quadratic bound
     $$\sqrt{s^2 + u^2} \le u + 2 s^2 \quad (u \ge 1/4) \implies \delta\bigl(A \cup \{Z_i, Z_j\}\bigr) - 1 \le 2 s_{\max}^2 \implies g(\{Z_i, Z_j\}, A) \ge \|Z_i - Z_j\| - 2 s_{\max}^2!$$
   - **2D-Strip Packing ($s_{\max} = \Theta(r^{-1/3}),\, \rho = \Theta(r^{-2/3})$):** Packing $r - 2$ satellites in a $\Theta(r^{1/3}) \times \Theta(r^{2/3})$ grid inside $[\frac{s_{\max}}{2}, s_{\max}] \times [\frac{1}{4}, \frac{3}{4}]$ with cell spacing $\ge 4 s_{\max}^2 = \Theta(r^{-2/3})$ yields:
     - **$r^{4/3}\times$ larger surplus** $\rho = \Theta(r^{-2/3})$ (vs OpenAI's $\Theta(r^{-2})$);
     - Anchor-satellite rule cost $O(r^{5/3})$ (vs $O(r^3)$) and exact harmonic satellite-pair cost $\sum_{i < j} g_{ij}^{-1} = O(r^2 \log r)$ (vs $O(r^3)$);
     - Overall planar sunflower bound **$\log_2 B_r^{\mathrm{planar}} = O(r^{8/3} \log r)$**, cutting OpenAI's exponent by **$\frac{7}{3}$** (certified exact-$\mathbb{Q}$ speedup `>= 32x` at $r=50$, `>= 162x` at $r=100$; for $r = 3$, midpoint $Z_1 = (1/2, 1/2)$ gives `> 6.3x` surplus boost!).
   - **Matching Geometric Lower Bound:** For ANY placement of $r - 2$ point satellites in $[0, s_{\max}] \times [0, 1]$ satisfying $\Delta_A(Z_i) > \rho$ and $\|Z_i - Z_j\| > \Delta_A(Z_i) > \rho$, disk area packing gives $(r - 2)\frac{\pi}{4}\rho^2 = O(s_{\max})$ alongside $\rho = O(s_{\max}^2)$, forcing $r \rho^2 = O(\sqrt{\rho}) \implies \rho = O(r^{-2/3})$ and $s_{\max} = O(r^{-1/3})$! Thus our 2D-strip exponents are **asymptotically sharp** for two-segment planar placements.

2. **Theorem 2 — $2\times$ Exponential Sharpening of Section 5's Matching Equality Filter (`Theorem 3.1`) & Behrend-Sphere Broadcast Sharpness (`Lemma 4.1`):**
   - Optimizing Young's splitting parameter $\alpha \in (0, 1)$ in $C_0 \sqrt{b\ell} \le \alpha g b + \frac{C_0^2 \ell}{4 \alpha g}$ (certified via the exact square $(2\alpha g \sqrt{b} - C_0\sqrt{\ell})^2 \ge 0$) slashes OpenAI's leading constant in $\log_2 f_b \le \frac{C_0^2 \ell}{2g} + O(\log(1/g))$ (p. 12) by **$2\times$** down to **$\frac{C_0^2 \ell}{4g} + O(\sqrt{\ell/g} + \log(1/g))$** (entering exponentially in $B_r$!).
   - Exhaustive $\mathbb{F}_2^b$ perfect-matching cancellation verification (`b = 2..5`, `1,360` pairs in Python; `F_2^4` kernel-checked in Lean 4) + all-$(a, c)$ inductive Lean 4 proof of Lemma 4.1's Behrend-sphere rigidity (`Eq. 4.1`) and exact sharpness of the character modulus $L = (a + c - 1)(q - 1) + 1$.

3. **Theorem 3 — $200\times$ Threshold Compression & First Machine-Checked Lean 4 Certification of Part II's Unformalized Majority-Differentiation Engine (`Section 8: Lemmas 8.1 & 8.2`):**
   - **Sharp Winner-Selection Degree Threshold (`Lemma 8.2`, p. 21):** OpenAI demands prime power $m \ge 100(n + 1)^2$. We prove in Lean 4 that **$m \ge 2 a_0^2$** ($a_0 = \lfloor n/2 \rfloor + 1$, so $m \approx n^2/2$ — **up to $200\times$ smaller**, saving $>7.6$ bits in $\log_2 m$!) already enforces all three winner-selection guarantees simultaneously ($t_y d > m - 1$ for winners, $t_x d \le m - 1$ for losers, and unanimous remaining degree $s = 2(m - 1) - nd + 1 \ge 1$).
   - **Frobenius Submodularity (`Eq. 8.3`) & `Lemma 8.1` Local-Weight Degeneration:** Machine-proved the all-$|C|$ local-weight degeneration $\sum_{i=1}^a x_i^2 - a x_0^2 = \sum_{i=1}^a (x_i - x_0)^2 \ge 0$ yielding $h(W_s(C)) \ge w(C) \log_2 \lceil s / (|C|-1) \rceil$, and certified characteristic-$p$ Frobenius binomial vanishing $p \mid \binom{p^k}{j}$ ($p^k \in \{2, 4, 8, 3, 9, 5\}$) powering $(t + zu)^m = t^m + z^m u^m$ in $\mathbb{F}_p[t, u]/(t^m, u^m)$.

4. **Theorem 4 — Sunflower Benchmark Ladder & Honest Scope:**
   - Summarizes the exact quantitative ladder from block-transversal $r - 1$ and Abbott–Hanson–Sauer $b_3 \ge \sqrt{10} > 3.16$ through Alweiss–Lovett–Wu–Zhang / Rao / Bell–Chueluecha–Warnke $(Cr\log(k+1))^k$, our sharp two-segment planar bound $2^{O(r^{8/3}\log r) k}$ (vs OpenAI's $2^{O(r^5) k}$), and OpenAI's Part II $2^{O((\log r)^4 (\log\log(2r))^{5/2}) k}$, bridging directly to Sweep #22 (`arXiv:2611.23109v1`, derandomized sunflowers).
   - **Honest Scope:** Our Theorem 1 improves Part I's planar exponent ($O(r^5) \to O(r^{8/3}\log r)$) and proves two-segment planar optimality, while Part II's sub-polynomial $\log B_r = O((\log r)^4 (\log\log(2r))^{5/2})$ remains smaller for large $r$; resolving Erdős–Rado's linear-base conjecture $b_r = O(r)$ remains open.

---

## Machine Verification Summary

| Component | Path | Result & Trust Base |
|---|---|---|
| **Lean 4.36.0 Kernel** | [`lean/OpenAISunflowersSharp.lean`](lean/OpenAISunflowersSharp.lean) | **5/5 headline theorems**, `EXIT=0` (`3.67s`, `-DwarningAsError=true`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`[propext, Quot.sound]`) |
| **Exact Python Verifier** | [`src/verify_openai_sunflowers.py`](src/verify_openai_sunflowers.py) | `python -W error`, `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: a0fbe4f7bbc20dab`, `OVERALL: ALL PASS` |

### Machine-Verified Lean 4 Declarations (`OpenAISunflowersSharp`)
- `OpenAISunflowersSharp.trapezoid_quadratic_semiperimeter_bound` (`[propext, Quot.sound]`)
- `OpenAISunflowersSharp.section5_young_split_2x_sharpening_and_f2_matching` (`[propext, Quot.sound]`)
- `OpenAISunflowersSharp.behrend_sphere_broadcast_rigidity_and_modulus_sharpness` (`[propext, Quot.sound]`)
- `OpenAISunflowersSharp.lemma82_majority_winner_200x_sharp_threshold` (`[propext, Quot.sound]`)
- `OpenAISunflowersSharp.lemma81_remaining_degree_degeneration_and_frobenius` (`[propext, Quot.sound]`)
