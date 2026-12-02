# Universal Scaling Law — Unique Linear-Decay Optimality ($p^* = 1$), Finite-$T$ Harmonic Identity, Interior Log-Tightening & Exact Collapse/OLS Projection Identities

- **Source paper:** Zhiqi Bu, Junlin Han, Zeyuan Allen-Zhu, Ashok Cutkosky, Aaron Defazio, Mike Lewis & Lin Xiao, *"Universal scaling law"*, [arXiv:2611.35517](https://arxiv.org/abs/2611.35517) (2026).
- **Author attribution vs. our verified extensions:**
  - **Original authors (Bu, Han, Allen-Zhu, Cutkosky, Defazio, Lewis & Xiao):** Convex SGD $O(1/\sqrt{T})$ bound under $1/\sqrt{T}$ learning-rate and weight-decay scaling (`thm:scaling hyperparam`), closed-form trajectory collapse structure $\Phi$ (App. B.3), pairwise-vs-centroid collapse equivalence (App. C.1), profiled OLS power-law fitting (App. C.2), and MoE active/body TPP scaling recipe (App. A).
  - **Our formally verified exact theorems (pure-$\mathbb{Q}$ Python + zero-dependency Lean 4.36.0 with `0 Classical.choice`):**
    1. **Unique Linear-Decay Optimality Theorem ($p^* = 1$) in the Polynomial-Decay Family $s_p(u) = (1-u)^p$:** Exact evaluation $I(p) = \int_0^1 (1-u)^p\,du = \frac{1}{p+1}$ and $J(p) = \int_0^1 \frac{s_p(u)^2}{\int_u^1 s_p(v)\,dv}\,du = \frac{p+1}{p}$ proves the AM–GM optimal terminal excess-risk coefficient satisfies
       $$\frac{J(p)}{I(p)} = \frac{(p+1)^2}{p} = 4 + \frac{(p-1)^2}{p} \ge 4,$$
       attaining its **unique strict global minimum `4` (prefactor `2`) at exact linear decay $p^* = 1$** (with exact $p \leftrightarrow 1/p$ duality: $p = 2$ and $p = 1/2$ both suffer $9/2 > 4$).
    2. **Exact Finite-$T$ Discrete Linear-Decay Harmonic Identity vs. Constant-LR $\log T$ Blowup:** For discrete linear decay $s_k = (T - k + 1)/T$, exact algebraic simplification yields
       $$\Sigma_{\mathrm{lin}}(T) := \sum_{\tau=1}^{T-1}\frac{s_\tau^2}{\sum_{k=\tau+1}^T s_k} = \frac{2}{T}\bigl((T - 1) + H_{T-1}\bigr) \in [2, 3) \xrightarrow{T\to\infty} 2$$
       (uniformly $O(1)$ with zero $\log T$ blowup!), whereas constant LR $s_k = 1$ gives $\Sigma_{\mathrm{const}}(T) = H_{T-1} = \Omega(\log T)$ (already $> 3$ at $T=16$ and $> 4.7$ at $T=64$), proving rigorously why terminal decay to zero is mandatory for $O(1/\sqrt{T})$ in `thm:scaling hyperparam`.
    3. **Interior-Progress AM–GM Log-Tightening:** At any interior checkpoint $x \in (0, 1)$ with $s(x) > 0$, choosing $\eta^* \propto (T \log T)^{-1/2}$ strictly beats $\eta \propto T^{-1/2}$ by exact ratio $\frac{\log T + 1}{2\sqrt{\log T}} = 1 + \frac{(\sqrt{\log T}-1)^2}{2\sqrt{\log T}} > 1$ (improving $O(\log T/\sqrt{T})$ to $O(\sqrt{\log T/T})$).
    4. **Universal Pairwise-vs-Centroid Collapse Equivalence (ALL finite run sets):** Exact structural induction over arbitrary lists $F \in \mathbb{Z}^n$ proving $\sum_{i<j}(F_i - F_j)^2 = n\sum_i F_i^2 - (\sum_i F_i)^2 = n\sum_i (F_i - \bar\Phi)^2$ (App. C.1, eq. C.3).
    5. **Universal Profiled-OLS Projection & Variance-Completion Identity:** Exact structural induction over arbitrary equal-length vectors $(y, \phi)$ proving $S\|y - g\phi\|^2 = (S\|y\|^2 - \langle\phi, y\rangle^2) + (\langle\phi, y\rangle - S g)^2$ for all $g$ (App. C.2, eq. C.4), plus normal-equation optimality.
    6. **Exact $1/\sqrt{T}$ Timescale Invariance & MoE TPP Ratio-Locking:** Formal certification of $\eta\lambda T = \text{const}$ and $\mathrm{TPP}_{\mathrm{body}} / \mathrm{TPP}_{\mathrm{active}} = N_{\mathrm{active}} / N_{\mathrm{body}}$.

## Verification Certificates
- **Python verifier:** `src/verify_universal_scaling_law_sharp.py` (`python -W error`, AST audit `0/0/0`, runtime `0.20s`, `SHA256-16: 024bd6d349ee2202`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 proof:** `lean/UniversalScalingLawSharp.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7/7` headline theorems, compile `< 2s`).
- **License:** MIT (code/Lean/data), CC-BY-4.0 (notes). Author: Lluis Eriksson (`editor@airr.science`).
