# Frontier Radar #54 — Dual Chow Polynomials Beyond Paving Matroids (`arXiv:2611.40956v1`)

**Date:** 2026-12-01  
**Sweep:** #54 (`OPP-2026-12-01-71`, Contribution #63)  
**Target:** Y. Liu, L. Wang, & Q. Xiao, *Real-rootedness of dual Chow polynomials of paving matroids*, [`arXiv:2611.40956v1`](https://arxiv.org/abs/2611.40956v1) (submitted 2026-11-30).  
**Contribution Package:** [`contributions/2026-12-01_dual-chow-truncation-coloop-paving-and-rank4-barriers/NOTE.md`](../contributions/2026-12-01_dual-chow-truncation-coloop-paving-and-rank4-barriers/NOTE.md)

---

## 1. Frontier Paper Assessment (`arXiv:2611.40956v1`)

Liu–Wang–Xiao prove that for every finite paving matroid $M$, both the dual Chow polynomial $\mathrm{H}^*_M(x)$ and the dual right augmented Chow polynomial $\mathrm{F}^*_M(x)$ have only negative real zeros and satisfy $\mathrm{H}^*_M(x) \preceq \mathrm{F}^*_M(x)$, confirming Conjecture 7.3 of Caiolo–Ferroni–Hoster (CFH26) for paving matroids via Hoster–Stump refined Eulerian interlacing sequences and Brändén's coefficient-monotonicity criterion.

**What remained open immediately after `2611.40956v1`:**
1. Does the paving-specific augmentation identity (`2611.40956v1` Lemma 3.3) generalize to arbitrary non-paving matroids?
2. Can real-rootedness and interlacing be pushed to an **all-rank non-paving matroid family** strictly beyond paving matroids (e.g., paving-plus-coloop $M \oplus \mathsf{U}_{1,1}$ or co-paving / elementary split matroids)?
3. How tight is the exact rank-4 interlacing inequality $\beta(1,2,3)\,\beta(2) \le (\beta(2,3) + \beta(1,3))\,\beta(1,2)$ across non-paving linear matroids?
4. Does $\mathrm{H}^*_M$ admit a binary "diamond product" for direct sums $M_1 \oplus M_2$ analogous to ordinary Chow polynomials $\mathrm{H}_{M_1 \oplus M_2} = \mathrm{H}_{M_1} \diamond \mathrm{H}_{M_2}$?

---

## 2. Direct Contributions Built & Verified (Contribution #62)

| Result | Scope & Precision | Verification |
|---|---|---|
| **Thm 1: Universal Truncation–Augmentation Equivalence** | $\widetilde{\Gamma}_P(z) = \Gamma_P(z) + z\,\Gamma_{\operatorname{Tr}_{r-1}(P)}(z)$ & $\mathrm{F}^*_P = (1+x)\mathrm{H}^*_P + x\,\mathrm{H}^*_{\operatorname{Tr}_{r-1}(P)}$ for **every** finite bounded graded poset $P$ ($r \ge 2$). Equivalent to $\mathrm{H}^*_P \preceq \mathrm{F}^*_P \iff \Gamma_{\operatorname{Tr}_{r-1}(P)} \preceq \Gamma_P$. | Lean 4 `truncation_augmentation_term_identity` (`[propext]`) + Python 12/12 non-paving/paving posets |
| **Thm 2A–2D: All-Rank Paving-Plus-Coloop $M \oplus \mathsf{U}_{1,1}$ & $r=35$ Branch Barrier** | Exact Hoster–Stump dual-deletion & positive $(g_i, f_i)$ expansion prove **$\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}}$ real-rooted for ALL paving $M$ of ALL ranks**; 3-term ring identity proves $\Gamma_{M+e} \preceq G_0$ for **all paving $M$**; constant-$\Phi$ law proves **full interlacing $\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}} \preceq \mathrm{F}^*_{M \oplus \mathsf{U}_{1,1}}$ & real-rootedness of $\mathrm{F}^*_{M \oplus \mathsf{U}_{1,1}}$ for ALL sparse paving $M$**; exact rational witness at $(r,n,h,j)=(35,700,105,1), \lambda_h = 4/5$ proves split-branch $W/D$ monotonicity fails at high rank! | Lean 4 `coloop_paving_positive_cancellation`, `coloop_paving_sw_term_identity`, `coloop_paving_sw_monotonicity_all_j`, `sparse_paving_wd_monotonicity_all_j` + Python `MOD2` |
| **Thm 3: Rank-4 Universal Identity & Tight $1 - O(1/q)$ Saturation** | Exact all-$q \ge 2$ proofs of interlacing & $\beta(1,3)$-only failure across $\mathrm{AP}_2(q)$ ($1 - 4/q$), $Q^+(3,q)$ ($1 - 4/q$), and $H(3,q^2)$ ($1 - 1/q$, with $\beta(2,3)$-only sharpness $1 - 1/q^2$!). | Lean 4 `rank4_ap2/qplus3/hermitian3_interlacing_all_q` + Python 55/55 checks |
| **Thm 4A: Smoking-Gun Non-Diamond Rigidity** | Pairwise-disjoint rank-4 paving pair $M_1 = (4^{26}, 6^5)$ vs $M_2 = (5^{19})$ on $n=134$: identical $(\mathrm{H}^*, \mathrm{F}^*)$, yet $\Gamma_{M_1 \oplus \mathsf{U}_{1,1}} - \Gamma_{M_2 \oplus \mathsf{U}_{1,1}} = -2 z^2$. | Lean 4 `non_diamond_rigidity_rank4_paving_cert` (**0 axioms!**) + Python `MOD4` |
| **Thm 4B: Exact Corank-2 Nullity-1 Co-Paving Formula** | $\mathrm{H}^*_{\mathsf{U}_{r,n}}(x) - \mathrm{H}^*_{\Lambda_{r,n; r-2, r-1}}(x) = (n-r+1) A_r(x) - (n-r)\, x\,\mathrm{H}^*_{\mathsf{U}_{r-2,r-1}}(x)$ for all $r \ge 3, n \ge r+1$ (10-line affine interpolation). | Lean 4 `corank2_nullity1_copaving_affine_interp` + Python 25/25 exact DP checks ($r=3..7$) |

---

## 3. Cross-Repo Bridges (`lluiseriksson`) & Next Frontier Targets

- **Direct Hub Bridges:** Pairs directly with Contribution #58 (`2026-12-01_matroid-z-and-right-chow-sharp-rank-thresholds-and-separations`, `arXiv:2611.33046` BCEL26) — contrasting ordinary Chow/Z log-concavity failure with dual Chow real-rootedness and interlacing stability across non-paving linear & split matroids.
- **Next Queued Frontier Targets (Sweep #55+):**
  - `arXiv:2611.41040v1` (Fan–Chen, *A proof of the Manickam–Miklós–Singhi conjecture* — already downloaded locally for forensic audit!).
  - `arXiv:2611.41062v1` (He–Ma, *Sharp fractional clique packings in clique-free graphs*).
  - `arXiv:2611.41076v1` (Douai, *On the lower bounds of the variance of a reflexive polytope*).
