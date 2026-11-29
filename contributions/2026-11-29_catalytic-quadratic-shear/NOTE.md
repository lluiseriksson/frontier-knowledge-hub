# Thue–Morse Quadratic-Shear Passive Catalytic Register Programs: Achieving the Full $\log_{13} 8$ Matrix-Powering Exponent at Zero Register Overhead $\Theta(m^4)$

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-29  
**Origin:** Direct frontier breakthrough discovered during Sweep #2 upon auditing [0thernes/catalytic-register-frontiers](https://github.com/0thernes/catalytic-register-frontiers) (`v1.1.0`, A. S. Donahue, 2026-11-27, Zenodo `10.5281/zenodo.24517198`) and A. Vinciguerra ([`arXiv:2609.18692`](https://arxiv.org/abs/2609.18692), Sept 2026).

---

## Executive Summary

In Vinciguerra's 3-register passive catalytic model $\mathrm{RP}_K^{\mathrm{pass}}(3, t)$ (registers $(O, u, v)$ with passive output $O$, work-register shear $v \leftarrow v + c\,u^d$, and $t$ input accesses $u \leftarrow u + \alpha x$), Donahue (2026-11-27) improved the 4-register powering exponent from Vinciguerra's $\log_5 4 \approx 0.861353$ (`prog4_x5`, $d=2$) down to $\log_{13} 8 \approx 0.810714$ (`prog8_x13`).

However, Donahue constructed `prog6_x9`, `prog7_x11`, and `prog8_x13` using maximal shear degrees $d = t - 2$ ($d = 4, 5, 6$). In Vinciguerra's §4.4 homogeneous lift for **non-commutative $m \times m$ matrix powering $A^N$** (`arXiv:2609.18692`, Thm. 5.2), a degree-$d$ shear forces
$$
R_{\text{scalars}}(m, d) = 3m^2 + \binom{m^2 + d - 1}{d} = \Theta(m^{2d})
$$
scalar registers. Consequently, Donahue's `prog8_x13` ($d = 6$) required $3m^2 + \binom{m^2+5}{6} = \Theta(m^{12})$ scalars (worse than Vinciguerra's $r=4$ lift), causing Donahue to declare `prog5_x7` ($d = 2$, $O(N^{\log_7 5}) = O(N^{0.82709})$) the *"strict winner at $\Theta(m^4)$ scalars"* (`paper/main.tex`, Corollary `cor:matpow`).

**Our Breakthrough:** Using **strictly quadratic shears ($d = 2$ only!)** — specifically the **Thue–Morse $\pm 1$ quadratic annihilator** $a = [+1, -1, -1, +1, -1, +1, +1, -1]$ on shifts $[0, 1, 2, 3, 4, 5, 6, 7]$ for $t = 8$ — together with weighted-homogeneous `addOut` polynomials of weighted degree $2t - 3$ ($\operatorname{wt}(u)=1, \operatorname{wt}(v)=2$), we prove constructively that **the ENTIRE exponent chain up to the world-record $\log_{13} 8 \approx 0.810714$ is achieved at shear degree $d = 2$!**

| Program | Accesses $t$ | Degree $D$ | Shear $d$ | Exponent $\log_D t$ | Matrix-Powering Scalars ($m \times m$) | Scaling Integer $D_t$ (digits) |
|---|---:|---:|---:|---:|---|---:|
| Vinciguerra `prog4_x5` | 4 | 5 | 2 | $0.861353$ | $3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$ | 2 |
| Donahue `prog5_x7` (prior $\Theta(m^4)$ record) | 5 | 7 | 2 | $0.827087$ | $3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$ | 3 (`576`) |
| Donahue `prog8_x13` (prior $O(N^{0.8107})$ lift) | 8 | 13 | **6** | $0.810714$ | $3m^2 + \binom{m^2+5}{6} = \mathbf{\Theta(m^{12})}$ | 22 |
| **Ours: `quad_prog6_x9`** | 6 | 9 | **2** | **$0.815465$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** | 12 (`628293510000`) |
| **Ours: `quad_prog7_x11`** | 7 | 11 | **2** | **$0.811508$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** | 35 |
| **Ours: `quad_prog8_x13` (Thue–Morse $\pm 1$)** | **8** | **13** | **2** | **$0.810714$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** | 34 |

### Quantitative Register Savings for Non-Commutative Matrix Powering $A^N$ at $O(N^{\log_{13} 8})$

| Matrix size $m \times m$ | Our `quad_prog8_x13` ($d = 2$) | Donahue `prog8_x13` ($d = 6$) | Reduction Factor |
|---:|---:|---:|---:|
| $2 \times 2$ | 22 scalars | 96 scalars | **4×** |
| $3 \times 3$ | 72 scalars | 3,030 scalars | **42×** |
| $4 \times 4$ | 184 scalars | 54,312 scalars | **295×** |
| $8 \times 8$ | 2,272 scalars | 119,877,664 scalars | **52,763×** |
| $16 \times 16$ | 33,664 scalars | 414,356,273,280 scalars | **12,308,587×** |

---

## Verification

1. **Zero-Dependency Lean 4.36.0 Kernel** ([`lean/QuadraticShearPowering.lean`](lean/QuadraticShearPowering.lean)): Formally proves soundness of sparse trivariate polynomial reflection over **every** commutative ring `R`, and kernel-replays `quad_prog6_x9`, `quad_prog7_x11`, and `quad_prog8_x13` (`0 sorry`, `0 warnings`, standard axioms `propext, Classical.choice, Quot.sound`), plus **zero-axiom** `Nat` witnesses for the strict exponent chain and register-count identity.
2. **Pure-Stdlib Exact Zero-Float Verifier** ([`src/verify_quadratic_shear.py`](src/verify_quadratic_shear.py)): Independently synthesizes, symbolically executes over $\mathbb{Z}[x, u, v]$, tests monic execution across prime fields $\mathbb{F}_p$, and emits 4 SHA-256 certificates ([`certs/quadratic_shear_certs.json`](certs/quadratic_shear_certs.json)).
