# Sweep #208 / Contrib #188 (OPP-2026-12-02-232): Unconditional `>404x` Approximation-Constant Collapse for Hard-Capacitated-Cable Facility Location, ARP, MDSDVRP & H-CLR (`arXiv:2611.40341`)

- **Target paper:** Jingyang Zhao and Mingyu Xiao, *"A Constant-Factor Approximation for Capacitated-Cable Facility Location with Hard Facility Capacities"* (`arXiv:2611.40341`).
- **Verifier:** `contributions/2026-12-02_hccfl_constant_collapse/src/verify_hccfl_constant_collapse.py` (`python -W error`, zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`).
- **Certificate:** `contributions/2026-12-02_hccfl_constant_collapse/certificates/hccfl_constant_collapse_cert.json` (SHA-256 `5fab090baf05ee648ccff9bb0c6bb1307b18f12e295dbe1f9ed1ac07aa5f4d0d`).
- **Lean 4.36.0 Formalization:** `contributions/2026-12-02_hccfl_constant_collapse/lean/HccflConstantCollapse.lean` (`12/12` theorems, `5/12` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Summary of Unconditional Breakthroughs (Zero New External Black Boxes)

Using ONLY the paper's own two black boxes (Friggstad et al. WADS 2025 $(2+\varepsilon)$-approximate quota-tree and An–Singh–Svensson SICOMP 2017 Theorem 14 / Abrams et al. `18`-approximate `2x`-capacity CFL rounding), we unconditionally collapse the H-CCFL constant from **$\Gamma = 2^{33} = 8{,}589{,}934{,}592$** down to **$< 21{,}218{,}991$** (**`404.82x` collapse** at concrete rational $\varepsilon_q = \varepsilon_b = 1/1000$; asymptotic limit as $\varepsilon \to 0^+$: **$< 21{,}164{,}628$**, **`405.86x` collapse**), simultaneously collapsing ALL FOUR main theorems of `arXiv:2611.40341` by **`> 404.82x`**:

| Problem | `arXiv:2611.40341` | Our Sharpened Bound ($\varepsilon = 10^{-3}$) | Asymptotic ($\varepsilon \to 0^+$) | Collapse Factor |
|---|---:|---:|---:|---:|
| **Local `lem:local` ($\Phi, C, c(\T)$)** | `15,198` / `30,366` / `7,932` | **`< 51.72`** / **`< 2,613.87`** / **`< 1,013.09`** | `< 51.67` / `< 2,610.72` / `< 1,012.72` | **`293.8x` / `11.61x` / `7.82x`** |
| **Theorem 1 (H-CCFL)** | `8,589,934,592` ($2^{33}$) | **`21,218,991`** | `21,164,628` | **`404.82x`** (`405.86x`) |
| **Theorem 2 (ARP, $3\Gamma$)** | `25,769,803,776` | **`63,656,973`** | `63,493,884` | **`404.82x`** |
| **Theorem 3 (MDSDVRP, $6\Gamma$)** | `51,539,607,552` | **`127,313,946`** | `126,987,768` | **`404.82x`** |
| **Theorem 4 (H-CLR, $20\Gamma$)** | `171,798,691,840` | **`424,379,820`** | `423,292,560` | **`404.82x`** |

## Key Technical Mechanisms (7-Stage Strict Ablation Ladder)

1. **Bottom-Up Edge-Disjoint Tree Clustering Lemma (replaces Euler tour in `clm:transport-feasible`, `~5x` jump alone!):**
   - Post-order greedy packing of child branches partitions $I_{\rm sm} \cap V(T^*)$ into entry-disjoint complete clusters $S$ with connected, **pairwise edge-disjoint** subtrees $\T_S$ satisfying $\sum_S c(\T_S) \le c(T^*) \le \Omega^0 + \tau$ (exact `2x` improvement over Euler tour's $2(\Omega^0 + \tau)$), cluster capacity $C_S \in [\mu Q, 2\mu Q)$ (residual $< \mu Q$), and per-entry blowup $\kappa_\mu = 2\mu/(\mu - 1)$. Verified across `630` deterministic weighted trees (`4,351` clusters, `0` violations).
   - Separating $c(\T_S)$ from $\min_{u \in S} c(u, J)$ in `eq:transport-group-connection` further drops the $\min c(u, J)$ coefficient from $2\rho_q + 1$ to $2\rho_q$.
2. **Decoupled Partial-Assignment / CFL Scaling ($\lambda = 23/2, \sigma = \lambda/(\lambda-2) = 23/19$, `~2x` further jump!):**
   - Decouples the partial-assignment arc capacity multiplier $\lambda > 2$ (which bounds $u_t$ receipt by $D_t/\lambda$, giving path-restoration scaling $\sigma = \lambda/(\lambda - 2) = 23/19 \approx 1.21$ instead of $2$) from the nonfree/group CFL capacity $b_j / (2\sigma)$ (preserving exact hard capacity $\sigma \cdot 2 \cdot b_j/(2\sigma) = b_j$ while cutting $I$-threshold $Y_i \ge 1/(2\sigma)$ and $c(F) \le 4\sigma\kappa_\mu\Omega$).
3. **Single-Cable Direct Delivery in `lem:large` (`5L -> 4L`) + Auxiliary CFL Edge Scaling ($s = 4\sigma$):**
   - For each complete merged group (fractional receipt $q \in [Q/2, Q)$), placing an integer capacity-$Q$ sink $h_{\rm sink}$ at $s_h \in V(\T)$ in the final integral min-cost assignment delivers $q_h^* \le Q$ units to $s_h$ via Lemma 3 (`<= 2L_g + tree`) and then routes $q_h^* \le Q$ units from $s_h$ to $h$ (or along $\T_\G$) on **one single cable** (`<= 2L_g`), giving **`4L + 2\tau`** (down from `5L + 2\tau`).
   - Scaling metric edge costs in $\I_{\rm aux}$ by $s = 4\sigma$ before Claim 1 yields $O' + 4L' \le O_1 + 4\sigma L_1 \le 36\sigma \Phi'_{\rm out} + 72\sigma \Lambda$, slashing opening cost coefficient from `720` to `36*23/19 = 43.58`!
4. **Exact Weighted Budget in $\mathcal{P}_B$ + $(1 + \varepsilon_b)$ Geometric Search + Asymmetric Potential in `lem:global` + Quota-Tree $(2 + \varepsilon_q)$:**
   - Replaces $\Omega + \Phi' + \ell \le B$ by $w_\Phi \Phi' + w_\Omega \Omega + w_\ell \ell \le B$ (feasible at $B^* = w_\Phi \Phi + (w_\Omega + w_\ell) C$), eliminates doubling (`2x`) in both `lem:local` and `lem:global`, uses Friggstad et al. $(2 + \varepsilon_q)$ instead of $\varepsilon_q = 1$, and eliminates power-of-2 rounding waste.

## Verification & Reproducibility

```bash
python -W error contributions/2026-12-02_hccfl_constant_collapse/src/verify_hccfl_constant_collapse.py
lean -DwarningAsError=true contributions/2026-12-02_hccfl_constant_collapse/lean/HccflConstantCollapse.lean
```

- **Python verifier:** `OVERALL: ALL PASS`, SHA-256 `5fab090baf05ee648ccff9bb0c6bb1307b18f12e295dbe1f9ed1ac07aa5f4d0d`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT=0`, `12/12` theorems (`5/12` 0-axiom, `0 Classical.choice`, `0 sorry`, `0 warnings`, `2.19s`).
