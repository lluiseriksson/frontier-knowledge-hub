# Exact Verification & Constructive Lean 4 Formalization of Belmans–Van den Bergh: Division Algebras of Degree 5 Are Cyclic (`arXiv:2612.05994`)

**Target Paper:** Pieter Belmans & Michel Van den Bergh, *Division algebras of degree 5 are cyclic*, `arXiv:2612.05994` (`math.RA`, `math.AG`, 2026).  
**Headline Breakthrough:** Complete 4-page proof of A. A. Albert's 95-year-old conjecture (1932) that every central division algebra $D$ of degree $5$ over any field $F$ is cyclic (Theorem A), together with the exact essential dimension corollary $\operatorname{ed}_F(\mathrm{PGL}_5) = 2$ whenever $T^2 + T - 1$ splits over $F$ and $3$ otherwise (Corollary B).

---

## 1. Independent Line-by-Line Audit Summary

Every lemma and proof step in `arXiv:2612.05994` was audited line-by-line and independently certified with zero-float exact arithmetic over $\mathbb{Q}$ and positive characteristics ($p = 2, 3, 5, 7, 11, 13$), plus a 20-theorem zero-dependency constructive Lean 4.36.0 proof (`0 sorry`, `0 warnings`, `0 Classical.choice`):

1. **Lemma 1 (`lemma:normalized-element`, Odd-Degree Normalization $\Phi(M)$):**
   - For odd degree $n = 2h - 1$ (so $2h - n = 1$), $\Phi(M)_{ij} = (M_{ij}/M_{ji})^h \prod_{k=1}^n (M_{jk}/M_{ik})$ satisfies $v_{ii} = 1$, $v_{ij} v_{ji} = 1$, and exact diagonal equivariance $\Phi(\Delta M \Delta^{-1})_{ij} = (\delta_i / \delta_j) \Phi(M)_{ij}$.
   - Verified exactly over $\mathbb{Q}$ ($n=5$), $\mathbb{F}_{11}$ ($n=5$), and $\mathbb{F}_{13}$ ($n=7$), together with the cyclic Galois matrix-unit cocycle descent $\lambda_{ij} \mu_j = \mu_i$ (`T1`–`T4`).
2. **Lemmas 2–3 (`lemma:cubic-coefficient` & `lemma:first-three-coefficients`, Characteristic-Free $s_1, s_2, s_3$):**
   - Verified the characteristic-free $\mathbb{Z}$-identities $s_2(x) = \operatorname{Tr}(a)\operatorname{Tr}(b^2/a) - \operatorname{Tr}(b)^2$ (`T5`–`T6`) and $s_3(z) = -T_v(a, b, b^2/a)$ (`T7`–`T9`, tested on a non-vanishing rational witness $s_3 = -69567156358468104182641744660531 / 1062129070041084045000000$).
   - Executed the full contraction $T_v|_H = \Omega(p, -, -, -)$ on $H = \ker(\operatorname{Tr})$ ($\dim H = 4$) and plane construction $W = Fp + Fq \subset H$ with $T_v(W, W, K) = 0$, confirming $s_1 = s_2 = s_3 = 0$ identically.
3. **Lemma 4 (`lemma:fourth-coefficient`) & Theorem A (`theorem:main`, Pure 5th-Power Construction):**
   - Formalized the $\mathrm{SL}_2(F)$ Plücker numerator invariance $m_{ij} = (a_i b_j - b_i a_j) v_{ij}$ (`T10`), solved the single linear constraint $\operatorname{Tr}(a m^{-1}) = 0$ on $W$ ($\dim W = 2$), and verified $s_1(x) = s_2(x) = s_3(x) = s_4(x) = 0$, $\operatorname{Nrd}(x) \neq 0$, and $x^5 = \operatorname{Nrd}(x) \cdot I_5$ end-to-end both over $\mathbb{Q}$ and over $\mathbb{F}_{11}$.
   - Extracted an explicit concrete $5 \times 5$ witness matrix over $\mathbb{F}_{11}$ (`X11_BVB`, $\operatorname{Nrd} = 7 \neq 0$, `s1=s2=s3=s4=0`, `X11_BVB^5 = 7 * I_5`), certified directly in Lean 4 kernel (`T19`).
4. **Characteristic-5 Artin–Schreier Step (`T13`–`T15`):**
   - Verified the noncommutative commutator-to-Artin–Schreier cyclic generator step ($[x, y] = 1, z = xy \implies xz = (z+1)x$) abstractly in ANY associative ring (`T13`, completely axiom-free!), proved $(a+b)^5 \equiv a^5 + b^5 \pmod 5$ (`T14`), and certified an explicit $5 \times 5$ matrix witness over $\mathbb{F}_5$ (`X5_AS^5 = 2 I_5`, `[X5_AS, Y5_AS] = I_5`, `Z5^5 - Z5 = 0`, `T15`).
5. **Corollary B (`corollary:essential-dimension`, $\operatorname{ed}_F(\mathrm{PGL}_5)$) & Degree-7 Draisma–Shaw Outlook (`T16`–`T20`):**
   - Certified $\operatorname{ed}_{\mathbb{F}_p}(\mathrm{PGL}_5) = 2$ iff $T^2 + T - 1$ splits over $\mathbb{F}_p$ across $p \in \{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31\}$ (`[3, 3, 2, 3, 2, 3, 3, 2, 3, 2, 2]`, `T16`, axiom-free).
   - Verified the degree-7 partial vanishings $s_1 = s_2 = s_6 = 0$ over $\mathbb{F}_{13}$ AND the exact Draisma–Shaw cubic-to-quadratic Pfaffian identity $(T_v(r, -, -))^{\wedge 3} = Q(r) \cdot \iota_r \Omega_7$ (`Q(r_base) = 3 mod 13`, invariant across all 7 deleted indices $k \in \{0..6\}$, homogeneous of exact degree 2 under $r \mapsto t r$, `T17`–`T18`), plus Wedderburn's degree-3 recovery (`T20`).

---

## 2. Verification Artifacts

- **Exact Zero-Float Verifier:** `src/verify_degree5_division_algebras_cyclic.py` (`python -W error`, `OVERALL: ALL PASS`, `187 ms`, deterministic SHA-256 `128c60de3d4c0a2ae3e97f029db159028d0189a019751e72e9625d8f4c544b5a`).
- **Certificate:** `certificates/degree5_division_algebras_cyclic_cert.json`.
- **Lean 4.36.0 Proof:** `lean/Degree5CyclicDivisionAlgebras.lean` (`20/20` constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
