# arXiv:2612.06288 — Universality of Entanglement Purification

- **Authors:** Allen Zang, Xinan Chen, Eric Chitambar, Martin Suchara, Tian Zhong
- **arXiv:** `2612.06288` (`quant-ph`, Dec 2026)
- **Role in Hub:** Complete classification of universal entanglement purification protocols (EPPs) for arbitrary multipartite pure entangled targets: rules out nontrivial SEP/LOCC universal EPPs without full-rank deficiency or mixed-marginal catalysis (with sharp $W_m$ depolarized counterexceptions for $m \ge 5$), while constructing explicit PPT universal instruments above a finite threshold $\tau_{n,k} < 1$ for every pure target.

## Exact Verified Highlights
1. **Explicit $64 \times 64$ Choi Matrix PPT Positivity & Sharpness (`Theorem thm:ppt`):**
   - Constructed the full $64 \times 64$ Choi operator $J_s$ and $16 \times 16$ failure operator $I - \kappa M$ over pure $\mathbb{Q}$ for $2 \to 1$ qubit Bell PPT purification ($\lambda_{2,1} = 1$, $\kappa = 2/13$, $\tau_{2,1} = 1/2$).
   - Certified exact rational $LDL^\top$ positive semidefiniteness of $J_s^\Gamma$ ($\min D = 0$) across Alice|Bob, strict failure $(I - \kappa M)^\Gamma \ge \frac{1}{2} I$, and proved sharpness: reducing $\lambda$ to `9/10` makes $J_s^\Gamma$ strictly indefinite.
   - Checked all 64 tensor eigenvalue combinations $3 y x_1 x_2 + (2-y)(2-x_1)(2-x_2) \ge 0$ in Lean.
2. **3-Qubit GHZ & Graph State Universal PPT Thresholds:**
   - Verified $\lambda_{2,1} = 7/3, \tau_{2,1} = 7/10$ and $\lambda_{2,2} = 63/5, \tau_{2,2} = 63/73$.
   - Checked $2 \to 2$ GHZ purification on inputs $F_1 = 19/20, F_2 = 9/10$: $\Fjoint = 95/102$, achieving effective single-copy fidelity $\sqrt{95/102} > 19/20$ with exact rational square excess $95/102 - (19/20)^2 = 589/20400 > 0$.
3. **Isotropic Cutoffs ($1/d$) & $W_m$ Depolarized LOCC Threshold Sharpness:**
   - Verified exact $LDL^\top$ Peres–Horodecki cutoffs $x \le 1/2$ ($d=2$) and $x \le 1/3$ ($d=3$).
   - Verified $W_3$ ordered filter constant $\beta = 23/28 < 1$ and unordered depolarized filter constant $\beta_m = \frac{m^m(m-1)^{1-m}-1}{2^m-1}$: proved $\beta_3 = 23/28 > 1/2$ and $\beta_4 = 229/405 > 1/2$, while $\beta_5 = 2869/7936 < 1/2$, establishing why $m \ge 5$ is sharp.
   - Checked $W_5$ odds boost $(3 + 1)/(2 \cdot 2869/7936) = 15872/2869 > 3$ and vacuum projection branching probabilities $a_m^2 = ((m-1)!)^2 / (m(m-1))^{m-1}$.

## Artifacts
- `verify_universal_epp.py` — Pure-stdlib zero-float rational matrix & $LDL^\top$ verifier (`OVERALL: ALL PASS`, `CERT_SHA256=108623710b86ca31b9712d1894d543108ad19b40b392ab21e2675c521c5470f5`).
- `UniversalEPP.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
