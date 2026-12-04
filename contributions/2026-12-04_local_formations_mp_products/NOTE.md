# Local Formations and Products of Mutually Permutable Subgroups (`arXiv:2612.05916`) — Order-72 Realization $E = \mathbb{F}_3^2 \rtimes D_8$, Coprime-Index Audits & Constructive Lean 4.36.0 Formalization

- **Paper:** A. F. Vasil'ev & T. I. Vasil'eva, *Local formations and products of mutually permutable subgroups of finite groups*, `arXiv:2612.05916` (`math.GR`, Dec 2026).
- **Verifier:** [verify_local_formations_mp_products.py](src/verify_local_formations_mp_products.py) (`python -W error`, zero floats, `OVERALL: ALL PASS`, `545 ms`, SHA-256 `10acb4065012b0725d052278707f51aedb5b5773f939d084f7408861c1814718`).
- **Lean 4.36.0 Formalization:** [LocalFormationsMPProducts.lean](lean/LocalFormationsMPProducts.lean) (20 theorems, zero external dependencies, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Vasil'ev & Vasil'eva resolve L. A. Shemetkov's two 1978 questions for mutually permutable ($\MP$) and coprime-index mutually permutable (weak $\MP$) products in local formations $\cU \subseteq \cF \subseteq \cX$:
1. **Theorem 1 (`Th1_2`):** For canonical local definitions $F, X$, $\cF$ is $\MP$-closed in $\cX \iff F(p)$ is $\MP$-closed in $X(p)$ for every prime $p$.
2. **Theorem 2 (`Th1_4`):** $\cF$ is weakly $\MP$-closed in $\cX \iff F(p)$ is weakly $\MP$-closed in $X(p)$ for every prime $p$.
3. **Theorem 3 (`Th1_5`):** Every hereditary local Shemetkov formation $\cF \supseteq \cU$ is $\MP$-closed.

Our independent audit confirms all three theorems, closes an implicit fullness step in Theorem 3 (showing $\cU \subseteq \cF \implies p \in \pi(F(p)) \implies f(p) = \cG_{\pi(F(p))}$ is full, `T8`), notes that Case I(d) in Theorem 1(1) is subsumed by Case I(b) (`T20`), and **explicitly constructs and kernel-certifies the minimal concrete order-72 realization of Theorem 1(2)'s semidirect-product proof:**

### Minimal Order-72 Realization $E = \mathbb{F}_3^2 \rtimes D_8 = (U V_1)(U V_2)$ (`T9`–`T16`)
- Take $\cF = \cU$ (supersoluble groups), $p = 3$, canonical local definition $F_{\cU}(3) = \cN_3 \cA(2)$, and $G = D_8 = V_1 V_2$ where $V_1 = \langle r^2, s \rangle \cong C_2^2$ and $V_2 = \langle r^2, rs \rangle \cong C_2^2$ are normal (hence mutually permutable) subgroups in $F_{\cU}(3)$, while $D_8 \notin F_{\cU}(3)$ (`T11`).
- Lift via the faithful **irreducible** $\mathbb{F}_3[D_8]$-module $U = \mathbb{F}_3^2$ ($r \mapsto \bigl(\begin{smallmatrix} 0 & 2 \\ 1 & 0 \end{smallmatrix}\bigr)$, $s \mapsto \bigl(\begin{smallmatrix} 1 & 0 \\ 0 & 2 \end{smallmatrix}\bigr)$, preserving `0` of the `4` lines in $\mathbb{P}^1(\mathbb{F}_3)$, `T9`–`T10`) to $E = U \rtimes D_8$ of order $72$.
- Exhaustive certification establishes:
  - $U = C_E(U) = \mathrm{F}_3(E)$ is the **unique minimal normal subgroup** of $E$ (`T12`–`T13`), so $|U| = 9$ (not prime) proves **$E \notin \cU$**!
  - $A = U V_1$ (`36` elems) and $B = U V_2$ (`36` elems) are both normal in $E$ (hence mutually permutable, realizing Lemma 2(2)) with $E = AB$ (`T14`), and **both $A, B \in \cU$** via explicit normal order-3 lines $\langle(1,0)\rangle, \langle(0,1)\rangle \trianglelefteq A$ and $\langle(1,1)\rangle, \langle(1,2)\rangle \trianglelefteq B$ (`T15`).
  - Crucially, $A$ and $B$ are **not totally permutable** ($\langle s \rangle \le A$ and $\langle rs \rangle \le B$ fail to permute since $s(rs) = r^3 \notin \langle rs \rangle \langle s \rangle$, `T16`), sharply separating mutually permutable products from Ballester-Bolinches & Pérez-Ramos's totally permutable $\cU$-closure (Lemma 6)!

---

## Theorem & Verification Inventory

| Component | Lean 4.36.0 Theorems (`0 Classical.choice`) | Python Exact Verification |
| :--- | :--- | :--- |
| Universal Group & Index Pillars | `T1` (Dedekind), `T2` (normal permutability), `T3` (Lemma 2(2) lifting), `T4` (coprime index $\implies G=AB$), `T5`–`T6` (Thm 2 index invariance), `T7` (TP $\implies$ MP), `T8` (Thm 3 fullness) | Verified across $E_{72}, S_3, A_4, E_{42}$ |
| Order-72 Realization $E = \mathbb{F}_3^2 \rtimes D_8$ | `T9`–`T16` (faithful irred rep, unique min normal $U$, $A,B \in \cU$ normal/MP, $E \notin \cU$, not TP) | Full `72`-element group audit (`545 ms`) |
| Coprime-Index & Weak $\MP$ Audits | `T17` ($S_3 = C_3 C_2$ MP & TP), `T18` ($A_4 = V_4 C_3$ not MP), `T19` ($E_{42} = \mathbb{F}_7 \rtimes C_6$ Dedekind & indices `3,2`), `T20` (Case I(d) subsumption) | Exhaustive $S_3, A_4, E_{42}$ audits |
