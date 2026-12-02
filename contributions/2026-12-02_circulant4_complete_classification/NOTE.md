# Sweep #211 / Contrib #189 (OPP-2026-12-02-235): Complete Classification of Well-Covered and Cohen–Macaulay 4-Regular Circulant Graphs $C_n(a, b)$ for ALL $n \ge 19$ (`arXiv:2611.41142`)

- **Target paper:** Subha Shree R and Bidwan Chakraborty, *"Cohen--Macaulayness of 4-regular Circulant Graphs $C_n(a,b)$"* (`arXiv:2611.41142`).
- **Verifier:** `contributions/2026-12-02_circulant4_complete_classification/src/verify_circulant4_complete_classification.py` (`python -W error`, zero-float exact $\mathbb{Z}$, `OVERALL: ALL PASS`).
- **Certificate:** `contributions/2026-12-02_circulant4_complete_classification/certificates/circulant4_complete_classification_cert.json` (SHA-256 `b63ff40d8e95dac725170b769fedde9172095686582415c47d949c5ae658fb4f`).
- **Lean 4.36.0 Formalization:** `contributions/2026-12-02_circulant4_complete_classification/lean/Circulant4CompleteClassification.lean` (`12/12` theorems, `3/12` 0-axiom including all `9,801` Cramer quadruples in-kernel, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Complete Resolution of the Main Open Classification Problem (`arXiv:2611.41142`, Remarks 5.1 & 5.3)

`arXiv:2611.41142` left open all non-well-coveredness cases with $g = \gcd(b, n) \le 5$ ($m$ even) and $g \le 3$ ($m$ odd) — in particular **every prime $n \ge 19$** and all $g = 1$ circulants $C_n(1, d)$ — and conjectured in Remark 5.1 that $n = 19$ is the exact threshold above which $n = 3a$ or $n = 3b$ characterizes well-coveredness.

We **unconditionally prove the complete classification for ALL $n \ge 19$ (to $\infty$):**

> **Theorem (Complete Classification of Connected 4-Regular Circulant Graphs for ALL $n \ge 19$):**
> Let $n \ge 19$ and $1 \le a < b \le \lfloor(n-1)/2\rfloor$ with $\gcd(n, a, b) = 1$.
> 1. **$C_n(a, b)$ is well-covered if and only if $n = 3a$ or $n = 3b$.**
> 2. **$I(C_n(a, b))$ is NEVER Cohen–Macaulay over ANY field for any $n \ge 19$.**
>    *(Combined with `arXiv:2611.41142`'s exhaustive $n \le 18$ table and Theorem 5.4 for disconnected circulants via $d = \gcd(n, a, b)$, this completely classifies well-coveredness and Cohen–Macaulayness for ALL 4-regular circulant graphs $C_n(a, b)$: there are exactly 8 connected Cohen–Macaulay 4-regular circulants in existence, all with $n \le 13$.)*

## Proof Architecture (Purely Algebraic, Zero Asymptotic Constants, Kernel-Verified)

1. **Local $P_3$-Isolation Principle:** If an independent set $I \subseteq V(G)$ isolates an induced $P_3 = \{x, v, y\}$ in $G - N[I]$ (meaning $I \cap N[P_3] = \emptyset$ and every external neighbor of $P_3$ has a neighbor in $I$), then extending any MIS $J$ of $G - N[I] - P_3$ by $\{v\}$ vs. $\{x, y\}$ produces two maximal independent sets of $G$ whose sizes differ by $1$, so $G$ is **not well-covered**.
2. **Four Explicit 4-Vertex $\mathbb{Z}^2$ $P_3$-Isolation Templates ($T_1..T_4$):**
   - $T_1$: $P_3 = \{(-1,0),(0,0),(0,1)\}$, $I = \{(-2,-1),(-2,1),(1,-1),(1,2)\}$ (`9` live forbidden vectors)
   - $T_2$: $P_3 = \{(-1,0),(0,0),(0,-1)\}$, $I = \{(-2,1),(-1,-2),(1,1),(2,-1)\}$ (`11` live forbidden vectors)
   - $T_3$: $P_3 = \{(-1,0),(0,0),(0,-1)\}$, $I = \{(-2,-1),(-1,2),(1,1),(1,-2)\}$ (`11` live forbidden vectors)
   - $T_4$: $P_3 = \{(-1,0),(0,0),(0,-1)\}$, $I = \{(-2,1),(-2,-1),(1,1),(1,-2)\}$ (`9` live forbidden vectors)
   - Under the group homomorphism $\varphi(p, q) = pa + qb \pmod n$, external-neighbor domination transfers automatically from $\mathbb{Z}^2$ to $C_n(a, b)$; a template fails only if $(a, b)$ satisfies one of its finite forbidden congruences $pa + qb \equiv 0 \pmod n$.
3. **Cramer's Rule + Bézout Universal Bound ($n \le 20$):**
   - Removing the 18 impossible (`(1,0),(0,1),(2,0),(0,2),(1,1),(1,-1)`), excluded well-covered (`(3,0),(0,3)`), and elementary-family vectors leaves `9, 11, 11, 9` live vectors ($9{,}801$ quadruples).
   - If ALL four templates fail on a connected non-special $C_n(a, b)$, then $(a, b)$ satisfies $v_i \cdot (a, b) \equiv 0 \pmod n$ for $i = 1..4$. By Cramer's rule and $\gcd(n, a, b) = 1$, $n$ divides $\gcd(|\det(v_i, v_j)| : 1 \le i < j \le 4)$.
   - Exhaustive verification across ALL **`9,801` live quadruples** (kernel-proved with `0` axioms in Lean 4 via `all_9801_live_quadruples_cramer_le_20`) shows:
     $$0 < \gcd(|\det(v_i, v_j)|) \le \mathbf{20}.$$
   - Hence **EVERY** non-special connected $C_n(a, b)$ ($n \neq 3a, 3b$) with **$n \ge 21$ (to $\infty$)** is killed by one of $T_1..T_4$.
4. **Exact $n \in \{19, 20\}$ Closure:** Only two isomorphism classes escape $T_1..T_4$ at $n \in \{19, 20\}$: $C_{19}(1, 4)$ (MISs `[0,2,5,7,10,12]` size 6 vs `[0,2,5,7,10,13,16]` size 7) and $C_{20}(2, 5)$ (MISs `[0,1,4,8,11,12]` size 6 vs `[0,1,4,7,8,11,14,17]` size 8), both kernel-certified in Lean 4.
5. **Exact Elementary Proofs for All Three Special Linear Families:**
   - **Family 1 (`2x`:** $b \equiv \pm 2a$ or $a \equiv \pm 2b \pmod n \implies C_n(a, b) \cong C_n(1, 2)$): $\{3,4,5\}$-gap compositions give MIS sizes $\lfloor n/3 \rfloor$ vs $\lfloor n/3 \rfloor - 1$ for ALL $n \ge 12$ (exact sharp).
   - **Family 2 (`3x`:** $b \equiv \pm 3a$ or $a \equiv \pm 3b \pmod n \implies C_n(a, b) \cong C_n(1, 3)$): $\{2,5\}$-gap compositions give MIS sizes $n/2$ vs $n/2 - 3$ (all even $n \ge 10$) and $(n-3)/2$ vs $(n-9)/2$ (all odd $n \ge 15$, exact sharp since $C_{13}(1, 3)$ is well-covered).
   - **Family 3 (`half`:** $2(a+b) = n = 2m \implies C_{2m}(a, m-a) \cong C_{2m}(1, m-1) \cong C_m[2K_1]$): twin blowup of $C_m$ gives MIS sizes $2\lfloor m/2\rfloor$ vs $2\lfloor m/2\rfloor - 2$ for $m = 6$ and ALL $m \ge 8$ ($n \ge 16$, exact sharp since $C_{14}(1, 6) \cong C_7[2K_1]$ is well-covered).
6. **Complete Cohen–Macaulay Consequence:** For $n \ge 19$, if $n \neq 3a, 3b$ then $C_n(a, b)$ is not well-covered (hence not CM); if $n = 3a$ then $a \ge 7 \ge 4$ (not CM by Thm 4.5 of `2611.41142`); if $n = 3b$ then $b \ge 7 \ge 5$ (not CM by Thm 4.4 of `2611.41142`).

## Verification & Reproducibility

```bash
python -W error contributions/2026-12-02_circulant4_complete_classification/src/verify_circulant4_complete_classification.py
lean -DwarningAsError=true contributions/2026-12-02_circulant4_complete_classification/lean/Circulant4CompleteClassification.lean
```

- **Python verifier:** `OVERALL: ALL PASS`, SHA-256 `b63ff40d8e95dac725170b769fedde9172095686582415c47d949c5ae658fb4f` (cross-checked on all `6,551` connected non-$3a/3b$ circulants for $n = 21..60$, `0` failures).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT=0`, `12/12` theorems (`3/12` 0-axiom including all `9,801` Cramer quadruples in-kernel, `0 Classical.choice`, `0 sorry`, `0 warnings`).
