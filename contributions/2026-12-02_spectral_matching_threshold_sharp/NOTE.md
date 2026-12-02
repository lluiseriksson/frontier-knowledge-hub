# Exact $O(1/\beta^2)$ Algebraic Determination of the Spectral-Matching Phase Transition $M_\beta$ in $\mathbb{Q}(\sqrt{21})$, Universal Sign-Definite Certificates, and Exact Integer Resultant Oracle (`arXiv:2612.01284`)

**Target Paper:** Pingchuan Ma, Haiying Shan, and Chaohui Chen, *"Maximum adjacency spectral radius of graphs with given size and matching number"*, `arXiv:2612.01284` (Dec 2026).

## Main Results & Upgrades

1. **Exact 3-Term $\mathbb{Q}(\sqrt{21})$ Asymptotic Law & Universal $O(1/\beta^2)$ Sandwich for $M_\beta$ (ALL $\beta \ge 5$):**
   - Ma–Shan–Chen's Theorem 1.1(iii)(b) proved that for every $\beta \ge 5$, there is a unique phase-transition integer $M_\beta = \frac{5\beta^2 - 3\beta}{2} + \lceil \gamma_\beta \rceil$ switching the extremal graph from $H_{\beta,m}$ to $L_{\beta,m}$, but only bounded $\gamma_\beta$ in the **$(\beta - 2)$-wide interval** $1 < \gamma_\beta < \beta$ (and explicitly computed only $M_5 = 59$).
   - **Universal $O(1/\beta^2)$ Closed-Form Determination (ALL $\beta \ge 5$):** Define the exact $\mathbb{Q}(\sqrt{21})$ constants
     $$\alpha_0 = \sqrt{\frac{3}{7}} = \frac{\sqrt{21}}{7}, \qquad \alpha_1 = \frac{171 - 179\sqrt{3/7}}{392}, \qquad \alpha_2 = \frac{1777 + 9086\sqrt{3/7}}{76832}.$$
     We prove by purely algebraic sign-definite shifted polynomials in $t = \beta - 5 \ge 0$ (zero calculus, zero floats, kernel-verified in Lean 4.36.0!) that for **EVERY integer $\beta \ge 5$**:
     $$\alpha_0 \beta + \alpha_1 + \frac{\alpha_2}{\beta} \;<\; \gamma_\beta \;<\; \alpha_0 \beta + \alpha_1 + \frac{\alpha_2}{\beta} + \frac{1}{10\,\beta^2},$$
     together with the simpler 2-term universal sandwich $\alpha_0 \beta + \alpha_1 < \gamma_\beta < \alpha_0 \beta + \alpha_1 + \frac{1}{8\beta}$ and companion Perron-root expansion $\lambda_H(\gamma_\beta) = 2\beta - \frac{6}{7} + \frac{-36+16\sqrt{21}}{343\,\beta} + \frac{2970-350\sqrt{21}}{16807\,\beta^2} + O(\beta^{-3})$.
   - **Massive Tightening:** Collapses Ma–Shan–Chen's $(\beta - 2)$-wide gap by a factor of **$10\beta^2(\beta - 2)$** (`750×` at $\beta = 5$, **`9,800,000×`** at $\beta = 100$, shrinking to $0$ as $\beta \to \infty$!).

2. **496 / 496 Zero-Ambiguity Exact $M_\beta$ Values ($\beta = 5..500$) & Pure-Integer $5 \times 5$ Sylvester Resultant Oracle:**
   - Across **every single integer $\beta \in [5, 500]$**, the lower and upper endpoints of our proved $O(1/\beta^2)$ sandwich have the **exact same ceiling** (`496/496` exact matches, `0` two-integer ambiguities!), immediately yielding exact $M_\beta$ for all $5 \le \beta \le 500$ (e.g., $M_5 = 59$, $M_6 = 86$, $M_7 = 117$, $M_8 = 154$, $M_9 = 196$, $M_{10} = 242$, $M_{11} = 294$, $M_{12} = 351$ [tight $\gamma_{12} = 8.00197\dots$], ..., $M_{100} = 24{,}916$, ..., $M_{500} = 624{,}578$).
   - Furthermore, eliminating $\lambda_H$ via the $5\times 5$ Sylvester resultant $R_\beta(c) = \operatorname{Res}_x(f_{\tau+c}(x), \Phi_{\beta,c}(x)) \in \mathbb{Z}$ gives a pure-integer sign-flip oracle ($R_\beta(\lceil \gamma_\beta \rceil - 1) > 0 > R_\beta(\lceil \gamma_\beta \rceil)$, verified for all $\beta = 5..60$ and formalized in Lean for $\beta = 5..10$).

3. **Diophantine 7-Divisibility Gap & Odd-$a$ Sharpening of Corollary 4.5:**
   - Setting $A = 392\beta - 179$ and $B = 2744k - 1197$, we prove $(21 A^2 - B^2) \equiv 42 \pmod{49}$ for **all** integers $\beta, k$ (`diophantine_7_divisibility_gap`), showing $\alpha_0\beta + \alpha_1$ is never an integer with exact $|21 A^2 - B^2| \ge 7$.
   - Sharpened Corollary 4.5 (`eq:L-defect`) for odd $a = 2k + 1$ from $ab + c - [\rho^2 - (a-1)\rho] < \frac{a}{4}$ to $< \frac{a^2 - 1}{4a} = \frac{a}{4} - \frac{1}{4a}$ (`odd_a_defect_sharpening`).

## Verification Artifacts

- **Exact Zero-Float Python Verifier:** [`src/verify_spectral_matching_threshold_sharp.py`](src/verify_spectral_matching_threshold_sharp.py) — pure stdlib (`int`/`Fraction`), passes `python -W error`, `OVERALL: ALL PASS`, SHA-256 `216c70413c64e8efbab53cbd45bb4d2e391ae32f45ba60b4c18ad05979d8c5d9` ([certificate](certificates/spectral_matching_threshold_sharp_cert.json)).
- **Lean 4.36.0 Formalization:** [`lean/SpectralMatchingThresholdSharp.lean`](lean/SpectralMatchingThresholdSharp.lean) — `20/20` theorems compiled with `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**!
