# arXiv:2611.39290 — Constructive Formalization & Infinite Fibonacci Tor Generalization for $w$-Operations in Trivial Ring Extensions

- **Paper:** Qing Li, *The $w$-operation and finiteness conditions in trivial ring extensions*, [arXiv:2611.39290](https://arxiv.org/abs/2611.39290) (`math.AC`).
- **Scope & Verification:** Pure-stdlib zero-float exact verifier ([verify_trivial_ext_w_operation.py](src/verify_trivial_ext_w_operation.py), `OVERALL: ALL PASS`, `451 ms`, SHA-256 `b958e4402151b60774ca0f033e1ba1dabf3ec2fca116630b315465b55b1257a9`) + 20-theorem zero-dependency constructive Lean 4.36.0 formalization ([TrivialExtWOperation.lean](lean/TrivialExtWOperation.lean), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary & Key Findings

1. **Finding F1 — Infinite Fibonacci Free Resolution & Exact All-Degree $\operatorname{Tor}_n$ Formula (Generalizing Remark 4.10, lines 2283–2301, `T15`–`T16`, `T19`–`T20`):**
   - Remark 4.10 exhibits the first four differentials $d_1, d_2, d_3, d_4$ of a free resolution of $R = \mathbb{Z}$ over $S = \mathbb{Z} \ltimes \mathbb{F}_2 = \mathbb{Z}[e]/(e^2, 2e)$ to show $\operatorname{Tor}_3^S(\mathbb{Z}, \mathbb{Z}) \cong (\mathbb{Z}/2\mathbb{Z})^2 \not\cong \mathbb{Z}/2\mathbb{Z} \cong M^{\otimes 3}$.
   - We prove constructively in Lean 4 (`T15`–`T16`) that the exact syzygy structure decomposes into an L-system of two local blocks — Block A ($x \mapsto ex$, kernel $2S + eS$, spawning $(T, E)$) and Block B ($(x, y) \mapsto 2x + ey$, kernel $eS \oplus (2S + eS)$, spawning $(E)$ and $(T, E)$) — yielding the **complete infinite minimal free resolution for ALL $n \ge 1$**:
     - Betti numbers: $\beta_n = F_{n+1}$ ($1, 1, 2, 3, 5, 8, 13, 21, 34, \dots$);
     - Exact Tor groups: $\operatorname{Tor}_n^{\mathbb{Z} \ltimes \mathbb{F}_2}(\mathbb{Z}, \mathbb{Z}) \cong (\mathbb{Z}/2\mathbb{Z})^{F_n}$ ($F_n = 1, 1, 2, 3, 5, 8, 13, 21, \dots$);
     - Strictly exceeds $\operatorname{rank}(M^{\otimes n}) = 1$ for EVERY $n \ge 3$ ($F_n \ge 2$).
   - Verified explicitly on matrix differentials $d_1, \dots, d_8$ (`d_k d_{k+1} = 0`, exact match with the paper's $d_1..d_4$, kernel-certified in `T19`).

2. **Universal Constructive Ring-Theoretic Core for $S = R \ltimes M$ (`T1`–`T14`, `T17`–`T18`):**
   - Formalized `CommRing (TrivExt R M)` over arbitrary `CommRing R` and `RMod R M`, `J^2 = 0`, homogeneous ideal criterion (`T1`–`T2`), **Lemma 3.2** ($G^2 \subseteq IS$ and $(a,x)(b,0)-(b,y)(0,x) = (ab,0) \implies I^2S \subseteq G$, `T3`–`T4`, exhaustively checked across finite trivial extensions $\mathbb{Z}/n\mathbb{Z} \ltimes \mathbb{Z}/m\mathbb{Z}$), **Theorem 3.3 & 3.4** (annihilator descent, $S$-linearity of $F_h, F_g$ via eq. (3.1), and converse representation on $IS$, `T5`–`T7`), and **Theorem 3.6(2)** relative $w$-closure step (`T8`).
   - Formalized **Example 3.10** ($G = S(x,1) + S(y,1)$ has $(x, 0) \notin G$ while $I^2S \subseteq G$, `T9` + $\mathbb{F}_5[x,y]/(x,y)^3$ RREF check), **Example 3.11** ($M = I = (x,y)$ GV-torsion-free yet not a $w$-module, `T10`), **Remark 4.3** & **Remark 4.14** refuting ZCKZ [2024] Theorem 2.4 via $(0, 1/2) \in \operatorname{Ann}_{\mathbb{Z} \ltimes \mathbb{Q}}(\theta) \setminus \theta R_2$ (`T11`), **Theorem 5.1(2) & (4)** conductor $(S:T) = (R:F) \ltimes M$ and split square-zero ring isomorphism $F \ltimes I \xrightarrow{\sim} A$ (`T12`–`T13`), **Proposition 4.10(2)** flat resolution exactness (`T14`), **Example 4.21** ($G \cap J = 0 \ltimes V, JG = 0 \ltimes ka$, `T17` + $\mathbb{F}_3^3$ finite verification), and **Section 5 CPI-extensions** (maximal collapse, comparability, and Example 5.6 cusp semigroup $\langle 2, 3 \rangle$ omitting only $1$, `T18`).

## Artifacts
- Verifier: [verify_trivial_ext_w_operation.py](src/verify_trivial_ext_w_operation.py)
- Certificate: [trivial_ext_w_operation_cert.json](certificates/trivial_ext_w_operation_cert.json)
- Lean 4.36.0 Proof: [TrivialExtWOperation.lean](lean/TrivialExtWOperation.lean)
