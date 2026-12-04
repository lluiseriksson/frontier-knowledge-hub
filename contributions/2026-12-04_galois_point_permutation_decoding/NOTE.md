# Permutation Decoding of Algebraic Geometry Codes from Galois Points: Sharp $O(q^2)$-Factor PD-Set Reduction & Regular-Action Completeness Erratum

- **Paper:** Satoru Fukasawa, *Permutation decoding of algebraic geometry codes from Galois points*, `arXiv:2612.02519` (`math.AG`, 2026).
- **Date:** 2026-12-04
- **Verification:** Pure-stdlib zero-float finite-field Python verifier (`src/verify_galois_point_permutation_decoding.py`, `OVERALL: ALL PASS`, `998 ms`, SHA-256 `be011b494e352b4f039e092f22d64ff09940892997ef74be72bc965d2e4e0fea`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof (`lean/GaloisPointPermutationDecoding.lean`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Summary of Target Paper (`arXiv:2612.02519`)

Using outer Galois points $P_1,\dots,P_r$ on the line $Z=0$ with Galois groups $G_0 = \{G_{P_1},\dots,G_{P_r}\}$ and ramification blocks $S = \bigsqcup_{i=1}^r S_i$, the paper formulates a general permutation-decoding criterion (Theorem 1) recovering Hermitian code $2$-PD sets (Section 2) and constructing multi-point AG code $2$-PD sets for:
1. **Borges–Fukasawa curves** $(x^{q^2}+x)^{q+1} + (y^{q^2}+y)^{q+1} + 1 = 0$ (Proposition 1: $[q^7-q^5, 3, q^7-q^5-q^3-q^2]_{q^4}$, $r = q^2-q$, $|H \setminus K| = q^7 - 2q^5 - q^4$);
2. **Dickson–Guralnick–Zieve (DGZ) curves** $D_1/D_2 = 0$ (Theorem 2 & Proposition 2: for $q > 2$, $\#S = q^4 - q^2 < 2g + 2 = q(q-1)(q^3-2q-2)+4$, bypassing Stichtenoth's injectivity threshold, with code $\Phi(\langle 1,x,y \rangle) = [q^4-q^2, 3, q^4-2q^2]_{q^2}$ and $|H \setminus K| = q^2(q-1)(q^3 - q - 1)$).

---

## 2. New Results & Rigor Errata Beyond `arXiv:2612.02519`

### Result A (NEW Sharp Theorem): $O(q^2)$-Factor Reduction of DGZ $2$-PD Sets via Coset Selection

In Theorem 1 and Proposition 2, taking the entire complement $H \setminus K$ includes all $|H/K| - 1$ nontrivial cosets of $K$. However, the proof of Theorem 1 uses ONLY **one** coset $K \alpha_i$ per block $i \in \{1,\dots,r-1\}$ (choosing a single $\alpha_i \in H$ mapping $S_i \to S_r$), plus $\{\mathrm{id}\}$ for pairs inside $S_r$:

> **Theorem (Sharp Coset-Selection $2$-PD Set).** Under the hypotheses of Theorem 1, choose for each $i \in \{1,\dots,r-1\}$ a single $\alpha_i \in H$ satisfying $\alpha_i G_{P_i} \alpha_i^{-1} = G_{P_r}$. Then
> $$\mathcal{S}_{\min} := \{\mathrm{id}\} \cup \bigcup_{i=1}^{r-1} K \alpha_i$$
> is a **complete** $2$-PD set (decoding ALL $\binom{|S|}{2}$ error pairs, including $\{R_1, R_2\} \subseteq S_r$) of size $(r - 1)|K| + 1$.
>
> **Application to Proposition 2 (DGZ Curve):** With $r = q + 1$, $S_{\infty} = \{(x,y) \in S : x \in \mathbb{F}_q\}$, $S_m = \{(x,y) \in S : y - mx \in \mathbb{F}_q\}$ ($m \in \mathbb{F}_q$), and $\alpha_m(x,y) = (y - mx,\, x) \in \operatorname{AGL}(2,q) = H$, we obtain an explicit **complete** $2$-PD set of size
> $$|\mathcal{S}_{\min}| = q^3(q - 1) + 1 \quad \text{versus Proposition 2's } |H \setminus K| = q^2(q-1)(q^3 - q - 1),$$
> achieving an asymptotic **$(q^2 - 1)\times$ size reduction** (Lean `T5`–`T7`).

| $q$ | Paper Prop. 2 ($|H \setminus K|$) | Our Sharp $\mathcal{S}_{\min}$ ($q^3(q-1)+1$) | Automorphisms Saved | Reduction Factor | Exhaustive Pair Verification |
| :-: | :-: | :-: | :-: | :-: | :--- |
| `2` | `20` | **`9`** | `11` | `2.2x` | `66 / 66` pairs over $\mathbb{F}_4$ ALL PASS |
| `3` | `414` | **`55`** | `359` | **`7.5x`** | `2,556 / 2,556` pairs over $\mathbb{F}_9$ ALL PASS |
| `4` | `2,832` | **`193`** | `2,639` | **`14.7x`** | Exact formula verified |
| `5` | `11,900` | **`501`** | `11,399` | **`23.8x`** | Exact formula verified |
| `7` | `98,490` | **`2,059`** | `96,431` | **`47.8x`** | Exact formula verified |

### Result B (Rigor Errata Caught in `arXiv:2612.02519`)

1. **Regular-Action Completeness Erratum in Theorem 1 & Proposition 1 (lines 89, 99, 224):** Whenever $H/K$ acts **regularly** on $G_0$ (which holds in BOTH Section 2's Hermitian curve where $|H/K| = q^2 = r$ AND Proposition 1's Borges–Fukasawa curve where $|H/K| = q^2 - q = r$; Lean `T10`, `T12`), every $\alpha \in H \setminus K$ moves $S_r$ to some $S_j$ ($j \ne r$), where only ONE point $Q_j$ is reserved as a check position. By pigeonhole (`T8`), $H \setminus K$ **fails** on ALL $\binom{|S_r|}{2}$ error pairs contained in $S_r$ (directly certified on the Hermitian curve: `1/1` $S_r$-pair fails at $q = 2$, `3/3` $S_r$-pairs fail at $q = 3$). Adjoining $\{\mathrm{id}\}$ restores completeness at size $|H| - |K| + 1$ (`T9`).
2. **Copy-Paste & Formula Typos:** Line 202 writes $\operatorname{Aut}(\mathcal{H})$ of $\mathcal{H}$ instead of $\operatorname{Aut}(X)$ of the Borges–Fukasawa curve $C$; line 270 has an unclosed parenthesis in $f(x, y)$; line 276 writes $y_0^q + y_0 = 0$ instead of $y_0^9 + y_0 = 0$ ($q^2 = 9$ for $q = 3$).

---

## 3. Verification Artifacts

- **Python Verifier:** [`verify_galois_point_permutation_decoding.py`](src/verify_galois_point_permutation_decoding.py) — `OVERALL: ALL PASS` (`998 ms`, exact $\mathbb{F}_4, \mathbb{F}_9, \mathbb{F}_{16}$ checks including Hermitian matrix lemma, Borges–Fukasawa $16$ $\varphi_{a,b}\varphi_{a,b}^{-1} = I_2$ pairs over $\mathbb{F}_9$, DGZ exact minimum distance $d = 8, 63$, and exhaustive $2,556$-pair decoding).
- **SHA-256 Certificate:** [`galois_point_permutation_decoding_cert.json`](certificates/galois_point_permutation_decoding_cert.json) — `be011b494e352b4f039e092f22d64ff09940892997ef74be72bc965d2e4e0fea`.
- **Lean 4.36.0 Formalization:** [`GaloisPointPermutationDecoding.lean`](lean/GaloisPointPermutationDecoding.lean) — 20 constructive theorems (`T1`–`T20`), zero imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
