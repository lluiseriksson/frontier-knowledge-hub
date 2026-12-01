# Frontier Radar #92 — Two Conjectures of Liu on Self-Orthogonal MDS Codes (`arXiv:2611.38114`)

- **Date:** 2026-12-01
- **Source:** [`arXiv:2611.38114`](https://arxiv.org/abs/2611.38114) (Vadim Genkin, *"Two conjectures of Liu on self-orthogonal MDS codes"*)
- **Contribution Built:** [`contributions/2026-12-01_liu-self-orthogonal-mds-f9-non-grs-three-length-and-veronese-duality/NOTE.md`](../contributions/2026-12-01_liu-self-orthogonal-mds-f9-non-grs-three-length-and-veronese-duality/NOTE.md) (**Contribution #105**, `OPP-2026-12-01-113`)
- **Domain:** Algebraic Coding Theory / Finite Projective Geometry / MDS Codes
- **Anti-Overlap Status:** Zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang–Mills (`lenovo-ym`), or Sweeps #1–#91.

---

## Core Findings & Four Unconditional Theorems

1. **Resolution of Liu's Untreated Second Open Case (`[q - 1, (q - 1)/2]`, $q \equiv 1 \pmod 4$) for ALL GRS & Single-Twist TGRS Codes + Three-Length Odd-$q$ GRS Dichotomy:**
   - Proves for **every** odd prime power $q \ge 3$ that NO $[q - 1, (q - 1)/2]$ GRS code (affine OR extended) is self-orthogonal, unconditionally closing `[4, 2]` over $\mathbb{F}_5$; proves via universal subset-sum covering in $\mathbb{Z}/(2k)\mathbb{Z}$ that NO single-twist self-dual TGRS code on $\mathbb{F}_q^*$ is MDS for any odd $q \ge 5$.
   - Completes the exact 3-length GRS dichotomy ($n \in \{q+1, q, q-1\}$): $n = q + 1$ iff $k \neq (q-1)/2$; $n = q$ for ALL $1 \le k \le (q-1)/2$; $n = q - 1$ iff $k \neq (q-1)/2$.
2. **Affirmative Resolution of Liu's Second Open Case at $q = 9$ via Explicit 0-Axiom Non-GRS Self-Dual $[8, 4, 5]$ MDS Code Over $\mathbb{F}_9$:**
   - Exhibits the symmetric $4 \times 4$ matrix $A = A^T$ over $\mathbb{F}_9 = \mathbb{F}_3[i]/(i^2 + 1)$ with $A^2 = -I_4$ yielding $G_9 = [I_4 \mid A]$ with $G_9 G_9^T = 0$ and ALL $\binom{8}{4} = 70$ $4\times 4$ minors nonzero (**0-axiom kernel-certified in Lean 4!**) — provably **non-GRS** (an explicit non-NRC 8-arc in $\mathrm{PG}(3, 9)$!) — plus exhaustive count **1,280** systematic $[8, 4, 5]$ self-dual MDS codes over $\mathbb{F}_9$ vs **0** over $\mathbb{F}_5$.
3. **Exact Regularity–Zero-Coordinate Duality & Veronese Kernel Dimension $\dim \ker V(H) = q - 4$:**
   - Proves $\operatorname{rank}(V(H)) = 6$ ($\dim \ker V(H) = q - 4$) for ALL hyperovals $H$ in $\mathrm{PG}(2, 2^m)$ ($q \ge 4$): at $q = 4$, all 6 points are nuclei ($\ker V = \{0\}$); for $q \ge 8$, a coordinate is forced zero in $\ker V(H)$ **iff** $H$ is regular with that unique nucleus ($d(C_V(H)) = 1 \iff H$ regular).
   - Certifies $\dim \ker V(H_{\mathrm{LS}}) = 12$, zero forced zeros, and an explicit 12-unit scaling generating a self-orthogonal $[18, 3, 16]$ MDS code on Lunelli–Sce over $\mathbb{F}_{16}$ (all $816$ $3\times 3$ minors kernel-verified in Lean 4!).
4. **Exact $\varphi(m) - 2$ Admissibility Dichotomy & $(q - 1)^2$-Fold Multi-Parameter Upgrade of Genkin's `Theorem 1.2`:**
   - Proves universally `∃ i in [2..m-2], gcd(i, m) = 1 ↔ m = 5 ∨ m >= 7` (explaining $m \in \{4, 6\}$ via $\varphi(4) = \varphi(6) = 2$) and lifts Genkin's $q/2$-code family to the $(q/2)(q - 1)^2$-code 3-parameter family $\lambda_{\alpha, \beta, c}(t) = \alpha(c + (\beta t)^{-1} + (\beta t)^{-2^i})$ ($\ge 225\times$ larger for all $q \ge 16$).

## Verification

- **Python Exact Finite-Field:** `verify_liu_mds_self_orthogonal_sharp.py` — `OVERALL: ALL PASS`, SHA-256 `67103273a5e1bb6cb92ebf1b88458eabde8292515b6362f5007b1323cbca88f7`.
- **Lean 4.36.0:** `LiuSelfOrthogonalMdsSharp.lean` — `7/7` theorems, `-DwarningAsError=true`, `EXIT 0` (`7.1s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2` literally 0-axiom including all 70 minors over $\mathbb{F}_9$, `1` `[propext]`-only across all 816 minors over $\mathbb{F}_{16}$, `4` `[propext, Quot.sound]`).
