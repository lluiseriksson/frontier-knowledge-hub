# Frontier Sweep #51 — Exact Boundary Collision Laws, Universal $\tau = 2$ One-Hole Removal, Cubic Strict-Undershoot Families, and an Infinite 5-Element Non-Overshooting Non-CM Family (`arXiv:2611.33046v1`, §8 Open Problem 3)

- **Date:** 2026-12-01
- **Sweep:** `#50` → Contribution `#59` / `OPP-2026-12-01-67`
- **Scout:** MSI (`192.168.8.116`, autonomous 24/7 `knowledge-scout`)
- **Primary Frontier Source:** P. Chaudhary & K. Khandelwal, *Undershoot of $h$-fold sumsets: Apéry spectra, similar ordering and the three-distance theorem*, `arXiv:2611.33046v1` (§8 Open Problem 3, Prop. 5.2).
- **Lluis Repo / Hub Synergy:** Complements `LuminaBench/solved-conjectures` (which addressed Open Problem 2 for 4-element sets $\{0, a, b, kb\}$) by tackling Open Problem 3 for $|A_0| \ge 5$ with structural universal laws, two infinite non-CM families, and exact minimal-diameter classifications.

## Key Results Delivered

1. **Exact Boundary Collision Laws (`hd = c₁ + c₂ - 1`, `c₁ + c₂ - 2`, `c₁ + c₂ - 3`):**
   - At $hd = c_1 + c_2 - 1$: $\mathrm{Tot}(I_h) - \mathcal{M} = L_1 L_2 \ge 1$. Proves sharpness of $(\tau - 1)d \le c_1 + c_2 - 2$ (strengthening Prop. 5.2) and gives a **Universal CM Overshoot Trigger** ($d \mid (c_1 + c_2 - 1)$ forces overshoot even when $\tau = 0$; minimal witness $\{0, 2, 8, 11\}$, $\mathrm{Tot} = 19 > 18$).
   - At $hd = c_1 + c_2 - 2$: $\mathrm{Tot}(I_h) - \mathcal{M} = (L_1 - 1)(L_2 - 1) - 1$; non-overshoot at a failing level holds iff $(L_1 = 1 \lor L_2 = 1)$ and $F_h = \{z\}$ is isolated ($\Psi_h = 1$), forcing exact equality $\mathrm{Tot}(hA_0) = \mathcal{M}$.
   - At $hd = c_1 + c_2 - 3$ with $L_1 = L_2 = 1$: $\mathrm{Tot}(I_h) - \mathcal{M} = (L_1' + 1)(L_2' + 1) + L_1' + L_2' \ge 1$.
2. **Universal One-Hole Removal Theorem ($\tau = 2$):**
   Abstract constructive theorem on `Nat → Prop`: $A \subseteq B \subseteq A \cup \{x\}$ and $x + B \subseteq 2A \implies hA = hB$ for all $h \ge 2$.
3. **Infinite Fixed-Size-8 Symmetric Non-CM Family $A_k^{\text{strict}}$ ($k \ge 3$) with Cubic Strict Deficit $\Theta(k^3) \to \infty$:**
   $A_k^{\text{strict}} = \{0, k, k+1, 2k, 2k+2, 3k+1, 3k+2, 4k+2\}$ has $\tau = 2$, $F_1 = \{2k+1\}$, $\mathrm{Tot}(A_k^{\text{strict}}) = 2k^2 - 4k + 3$, $\mathcal{M} = 2\binom{k+1}{3}$, sharp phase transition at $k = 3$ (overshoot $+1$) vs **all $k \ge 4$** (zero overshoot and strict cubic deficit $\frac{k^3 - 6k^2 + 11k - 9}{3} \to \infty$).
4. **Infinite 5-Element Non-Overshooting Non-CM Family $A_{2r+1} = \{0, 2r+1, 4r+1, 4r+3, 8r+4\}$ ($r \ge 2$):**
   Generalizes Bermejo–Gimenez's $\{0, 5, 9, 11, 20\}$ ($r = 2$) to an infinite family (with parity dichotomy: even $m \ge 4$ are CM, odd $m = 2r+1 \ge 5$ are non-CM with $z_r = 4r^2 + 3r + 2 \in I_{r+1} \setminus (r+1)A_{2r+1}$, $z_r \pm 1 \in (r+1)A_{2r+1}$, $(r+1)d = c_1 + c_2 - 2$, $L_1 = L_2 = 1$, $3\mathcal{M}(r) = r(8r^2 + 30r + 19)$, zero overshoot).
5. **Exhaustive Minimal-Diameter Classifications:**
   - 5-sets: $d_{\min} = 20$ sharp (0 for $d \le 19$; exact 4 at $d = 20$; 11 for $d \le 24$, 0 strict).
   - 6-sets: 4 strictly undershooting non-CM sets already at $d = 16$ (max deficit 3 at $\{0, 4, 5, 9, 12, 16\}$).

## Verification Summary

- **Python Verifier:** `contributions/2026-12-01_sumset-undershoot-boundary-collision-and-noncm-families/src/verify_sumset_undershoot_noncm.py`
  - `AST_AUDIT: float_lits=0 float_calls=0 ast_Div=0 PASS`
  - `SHA256-16: 84712108fd911075`, `OVERALL: ALL PASS`
- **Lean 4.36.0 Kernel:** `contributions/2026-12-01_sumset-undershoot-boundary-collision-and-noncm-families/lean/SumsetUndershootNonCM.lean`
  - 7/7 headline theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
