# Frontier Science Radar — Sweep #40 (2026-12-01)

**Target:** [`kolinhuang0427/open-math-results/targets/alexeev-1102.0072-nonabelian-grouptensor`](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/alexeev-1102.0072-nonabelian-grouptensor) (direct user batch item #6, resolving Alexeev–Forbes–Tsimerman, [arXiv:1102.0072v1](https://arxiv.org/abs/1102.0072))  
**Contribution Built:** [`contributions/2026-12-01_nonabelian-group-tensor-sharp-exponents/`](../contributions/2026-12-01_nonabelian-group-tensor-sharp-exponents/NOTE.md) (Contribution #47 / `OPP-2026-12-01-55`)  
**Verification:**
- **Lean 4.36.0 (`-DwarningAsError=true`):** `GroupTensorSharpenings.lean` — **7/7 theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, **4 zero-axiom theorems**).
- **AST-pure Python (`python -W error`):** `verify_group_tensor_sharpenings.py` — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: 0c7f89bc88b11485`, `OVERALL: ALL PASS`.

---

## 1. Forensic Audit of `alexeev-1102.0072-nonabelian-grouptensor`

1. **Mathematical Soundness:** Audited `PROOF.md` end-to-end (Karatsuba abelian bound $n^{7/4}$, non-normal subgroup coset reduction Lemma 1.2, CFSG simple-group exponent $|S|^{207/104}$ & $|S|^{(1-1/250)d}$, fixed-group $(2^{-1/8}|G|)^d$, and 2-step nilpotent elementary 2-group $|P|^{11/6}$). All arguments are mathematically sound, with **zero Lean 4 formalization** in the source repo.
2. **Slack Identified & Exploited:**
   - Lemma 1.1 stopped at Karatsuba base $n \le 3$, yielding $n^{7/4}$; synthesizing a **pure-$\mathbb{Z}$ division-free 13-multiplication identity for $n=5$** (valid over $\mathbb{F}_2$ and every ring!) upgrades this to **$n^{5/3}$** for ALL $n \ge 1$ (**$+33.3\%$ saving**).
   - Fixed-group Cauchy reduction gives $R_3 \le \frac{3}{4}|G|^2$ for EVERY nontrivial $G$ ($p=2: 3/4$, $p=3: 2/3$, $p\ge 5: 5^{-1/3}<3/4$), sharpening $(2^{-1/8}|G|)^d$ to **$(\frac{\sqrt{3}}{2}|G|)^d$** (tight at $\mathbb{Z}_2/\mathbb{F}_2$, verified exhaustively over all 27 rank-1 tensors).
   - Combining $n^{5/3}$, exact $2^a/3^a$ Karatsuba, $Z(U)\cong\mathbb{Z}_2^f$ for ${}^2F_4(q)$ ($2^{100}>3^{63}$), and elementary Sylow–Miller on all 26 sporadics (worst: Monster $M$, $2^{46}\implies a=7$, $D_{\mathrm{need}}=61.639<63$) tightens CFSG simple groups from $|S|^{207/104}$ & $|S|^{(1-1/250)d}$ to **$|S|^{125/63}$** & **$|S|^{(1-1/150)d}$** (**$+65\%/+66.7\%$ larger saving**).
   - Tightening the Chernoff threshold to $\alpha = 9/40$ ($40^{40} < 2^{31}\cdot 31^{31}\cdot 9^9$) sharpens 2-step nilpotent 2-groups from $|P|^{11/6}\approx |P|^{1.8333}$ to **$|P|^{89/49}\approx |P|^{1.8163}$** (within $0.0014$ of the Shannon limit $1.8149$).

---

## 2. Bridges to `lluiseriksson` Repositories & Next Frontier Queue

- **Linked `lluiseriksson` repos:** `algebraic-complexity-tensor-rank-geometry`, `nonabelian-fourier-representation-geometry`, `finite-group-cohomology-invariant-geometry`.
- **Next High-Priority Sweep (#41):** Rigidity & Local Optimality Theorem for Lluis's brand-new 246th public repo [`lluiseriksson/ramsey-multiplicity-k6`](https://github.com/lluiseriksson/ramsey-multiplicity-k6) ($\mathbb{F}_2$-rank $1921 = |E|-|V|+1$ uniqueness of $\beta_{K_3}$ up to vertex switching, forced $+1$ locking of all $21{,}504$ Blue $C_4$'s including non-Abelian $O(d)$ holonomy obstruction, exact $G_F$-orbit strict local optimality on $[0,1]^{1023}$, and exact $m$-block $C_4$ trace barrier).
- **Zero Overlap:** Strictly disjoint from `pc-main` (Erdős #86) and `lenovo-ym` (4D Yang–Mills / `hRpoly`, `STRICT_NON_INTERRUPTION`).
