# Cycle #444 — *Second-order classical capacity of entanglement-breaking quantum channels* (`arXiv:2612.05246`)

- **Authors:** Zhiwei Song, Kun Fang (CUHK-Shenzhen)
- **Domain:** `quant-ph` / `math-ph`
- **OV Check:** `OV=0` (staged `..\papers\2612_05246\EB_Second_Order_2.tex`)

## Core Technical Results Audited & Verified (`Q[log2^-1, delta, x]`, zero floats)
1. **Theorem `thm:main` (Second-Order Classical Capacity of EB Channels):**
   - Establishes $\log M(n, \varepsilon) = n C(\mathcal{N}) + \sqrt{n V_\varepsilon(\mathcal{N})}\,\Phi^{-1}(\varepsilon) + o(\sqrt{n})$ for all finite-dimensional memoryless entanglement-breaking channels ($V_\varepsilon = V_{\min}$ for $\varepsilon \le 1/2$, $V_{\max}$ for $\varepsilon > 1/2$), proving entangled encoding yields no second-order advantage over product codewords.
2. **Proposition `pro:superlog` (Positive-Dispersion EB Channel with $+c_\varepsilon n^{1/3}$ Correction):**
   - Explicitly constructed $\mathcal{N}_* : \mathbb{C}^8 \to \mathbb{C}^4$ from $w = \frac{1}{8}(1,1,2,4)$, $b = \frac{1}{4}(5,-1,-8,4)$, $a = \frac{31}{22\log 2}(-5,-5,-2,12)$.
   - Verified over pure $\mathbb{Q}$: $S(w) = \frac{7}{4}\log 2$, $C(\mathcal{N}_*) = \frac{1}{4}\log 2$, channel dispersion $V = \frac{11}{16}(\log 2)^2 > 0$, derivative coefficient $\sum_k b_k(\log w_k)^2 = 2(\log 2)^2$, and all 6 linear/cubic calibration identities ($\sum a_k = \sum b_k = (\log w)\cdot b = \sum \frac{b_k a_k}{w_k} = \sum \frac{b_k^3}{w_k^2} = 0$, $(\log w)\cdot a = \sum \frac{b_k^2}{w_k} = 31$).
   - Verified exact POVM completeness $\sum_{k=0}^3 E_k = I_2$ and strict positivity at rational test coupling $\delta = 1/20$, uniform cyclic average $I_4/4$, and exact symbolic multivariate Taylor expansion in $\mathbb{Q}[\log^{-1} 2, \delta, x]$ showing exact cancellation of all $O(\delta^2 u)$ and $O(\delta^3)$ terms in $S(q_\delta(x)) - S(w) = \frac{31}{8}\delta^2 x^4 + O(\delta^2 x^6, \delta^4 x^4)$.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_eb_second_order_capacity.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `EbSecondOrderCapacity.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
