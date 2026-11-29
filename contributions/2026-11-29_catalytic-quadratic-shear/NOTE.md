# Thue–Morse Quadratic-Shear Catalytic Powering & Exact Hilbert-Rank Divisibility Dichotomy ($d \mid (2t - 4)$)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-29  
**Origin:** Direct frontier breakthroughs discovered during Sweeps #2–#3 upon auditing [0thernes/catalytic-register-frontiers](https://github.com/0thernes/catalytic-register-frontiers) (`v1.1.0`, A. S. Donahue, 2026-11-27, Zenodo `10.5281/zenodo.24517198`) and A. Vinciguerra ([`arXiv:2609.18692`](https://arxiv.org/abs/2609.18692), Sept 2026).

---

## Executive Summary

We establish **two complementary theorems** that jointly resolve the register-efficiency frontier and exact span-dimension structure of 1-way 3-register passive catalytic powering programs (`Pass3Instr` over $(O, u, v)$ with $t$ input accesses on $u$ and shear degree $d \ge 2$):

1. **Constructive Breakthrough (Thue–Morse Quadratic-Shear Powering, `QuadraticShearPowering.lean`):**
   Using **strictly quadratic shears ($d = 2$ only!)** — specifically the **Thue–Morse $\pm 1$ quadratic annihilator** $a = [+1, -1, -1, +1, -1, +1, +1, -1]$ on shifts $[0,\dots,7]$ for $t = 8$ — we build explicit programs `quad_prog6_x9`, `quad_prog7_x11`, and **`quad_prog8_x13`** achieving the full world-record exponent $O(N^{\log_{13} 8}) = O(N^{0.81072})$ in Vinciguerra's §4.4 non-commutative matrix-powering lift using only **$3m^2 + \binom{m^2+1}{2} = 2m^2 + \binom{m^2+2}{2} - 1 = \Theta(m^4)$** scalar registers. This refutes Donahue's claimed $\Theta(m^4)$ Pareto optimality of `prog5_x7` (`cor:matpow`) and slashes Donahue's sextic `prog8_x13` lift ($3m^2 + \binom{m^2+5}{6} = \Theta(m^{12})$) by an asymptotic factor of **$\Theta(m^8)$** (12.3 million× smaller at $m = 16$).
2. **Exact Algebraic Structure Theorem (Hilbert-Rank & $d \mid (2t - 4)$ Divisibility Dichotomy, `HilbertRankBarrier.lean`):**
   We prove that for **every** 1-way weighted-homogeneous 3-register passive program with $t$ accesses on $u$ and shear degree $d \ge 2$:
   - **Universal Span Ceiling:** $\dim \mathcal{V}_{t, d, D} \le t \cdot \lceil D/d \rceil$ (via binomial shift invariance $v_k^{\text{post}} = v_k^{\text{pre}} + c_k u_k^d$ plus the exact telescoping syzygy $\sum_{k=0}^{t-1}((v_0+\Delta_k)^q - (v_0+\Delta_{k-1})^q) = 0$ when $d \mid D$).
   - **Sharp Full-Span Barrier at $D = 2t - 3$:** Comparing $t \cdot \lceil D/d \rceil$ against the exact ambient weighted-degree monomial count $M(d, qd+r) = (q+1)(r+1+\frac{dq}{2})$ proves **full span is strictly impossible for all $D \ge 2t - 2$** (with exact guaranteed codimension $\ge t$ at $D = 2t - 2, d = 2$).
   - **Exact Boundary Divisibility Law:** At $D = 2t - 3$, full-span equality $t \cdot \lceil D/d \rceil = M(d, 2t-3)$ holds **if and only if $D \equiv 1 \pmod d$, i.e., $d \mid (2t - 4)$** — explaining why at $t = 8$ ($2t - 4 = 12$) shears $d \in \{2, 3, 4, 6\}$ succeed while $d = 5$ fails!
   - **Universal Admissibility of $d = 2$:** Because $2 \mid (2t - 4)$ and $2 \le t - 2$ for **all** $t \ge 4$, $d = 2$ is the **unique** minimal shear degree universally admissible across the entire $t \ge 4$ hierarchy.

---

## Quantitative Comparison for Non-Commutative Matrix Powering $A^N$

| Program | Accesses $t$ | Degree $D$ | Shear $d$ | Exponent $\log_D t$ | Matrix-Powering Scalars ($m \times m$) |
|---|---:|---:|---:|---:|---|
| Vinciguerra `prog4_x5` | 4 | 5 | 2 | $0.861353$ | $3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$ |
| Donahue `prog5_x7` (prior $\Theta(m^4)$ record) | 5 | 7 | 2 | $0.827087$ | $3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$ |
| Donahue `prog8_x13` (prior $O(N^{0.8107})$ lift) | 8 | 13 | **6** | $0.810714$ | $3m^2 + \binom{m^2+5}{6} = \mathbf{\Theta(m^{12})}$ |
| **Ours: `quad_prog6_x9`** | 6 | 9 | **2** | **$0.815465$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** |
| **Ours: `quad_prog7_x11`** | 7 | 11 | **2** | **$0.811508$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** |
| **Ours: `quad_prog8_x13` (Thue–Morse $\pm 1$)** | **8** | **13** | **2** | **$0.810714$** | **$3m^2 + \binom{m^2+1}{2} = \Theta(m^4)$** |

| Matrix size $m \times m$ | Our `quad_prog8_x13` ($d = 2$) | Donahue `prog8_x13` ($d = 6$) | Reduction Factor |
|---:|---:|---:|---:|
| $2 \times 2$ | 22 scalars | 96 scalars | **4×** |
| $3 \times 3$ | 72 scalars | 3,030 scalars | **42×** |
| $4 \times 4$ | 184 scalars | 54,312 scalars | **295×** |
| $8 \times 8$ | 2,272 scalars | 119,877,664 scalars | **52,763×** |
| $16 \times 16$ | 33,664 scalars | 414,356,273,280 scalars | **12,308,587×** |

---

## Proof Sketch of the Universal Span Ceiling $\dim \mathcal{V}_{t, d, D} \le t \cdot \lceil D/d \rceil$

1. **Post-Update Redundancy (Binomial Shift Invariance):** At each step $k \in \{0, \dots, t-1\}$, $v_k^{\text{post}} = v_k^{\text{pre}} + c_k u_k^d$. Hence for every $a + d b = D$,
   $$u_k^a (v_k^{\text{post}})^b = \sum_{j=0}^{b} \binom{b}{j} c_k^{b-j}\, u_k^{D - d j} (v_k^{\text{pre}})^j,$$
   so post-update monomials lie strictly inside the pre-update span at step $k$.
2. **Case $d \nmid D$:** Each step $k$ contributes $\lfloor D/d \rfloor + 1 = \lceil D/d \rceil$ generators ($b = 0, \dots, \lfloor D/d \rfloor$), giving $\dim \mathcal{V}_{t, d, D} \le t \cdot \lceil D/d \rceil$.
3. **Case $d \mid D$ ($D = q d$):** For $k \ge 1$, the top $a = 0$ generator $(v_k^{\text{pre}})^q = (v_{k-1}^{\text{post}})^q$ already lies in the step-$(k-1)$ span, leaving $t q + 1$ generators ($t q$ with $b < q$, plus $v_0^q$). Moreover, clean restoration ($\Delta_{t-1} = \Delta_{-1} = 0$) enforces the exact telescoping syzygy
   $$\sum_{k=0}^{t-1} \Bigl((v_k^{\text{post}})^q - (v_k^{\text{pre}})^q\Bigr) = 0,$$
   a nontrivial linear dependence among the $t q$ generators with $b < q$, dropping the rank by at least $1$ back to $\le t q = t \cdot \lceil D/d \rceil$. $\square$

*(Epistemic note: $\dim \mathcal{V}_{t,d,D} < M(d, D)$ proves unconditionally that full span fails for all $D \ge 2t - 2$ and that generic degree-$D$ polynomials are unreachable; proving specifically $x^D \notin \mathcal{V}_{t,d,D}$ for all $D \ge 2t - 2$ and all shifts is verified computationally for $t \le 6$ via dual apolarity vectors and remains a sharp open formalization target.)*

---

## Verification Artifacts

1. [`lean/QuadraticShearPowering.lean`](lean/QuadraticShearPowering.lean) — Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 warnings`): kernel-checked clean execution of `quad_prog6_x9`, `quad_prog7_x11`, and Thue–Morse `quad_prog8_x13` over every `CRing R`, plus zero-axiom exponent chain and register identity.
2. [`lean/HilbertRankBarrier.lean`](lean/HilbertRankBarrier.lean) — Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`): 8/8 theorems proving the closed-form monomial count, strict full-span barrier for all $D \ge 2t - 2$, exact $d \mid (2t - 4)$ boundary divisibility dichotomy, universal admissibility of $d = 2$, and exact codimension-$t$ gap.
3. [`src/verify_quadratic_shear.py`](src/verify_quadratic_shear.py) & [`certs/quadratic_shear_certs.json`](certs/quadratic_shear_certs.json) — Pure-stdlib zero-float symbolic & $\mathbb{F}_p$ verifier emitting 4 SHA-256 certificates (`ALL PASS`).
