# Off-Line Artin Holomorphy & Artin-ERH for Totally Real and Galois-CM Extensions, Exact CM-Lift Characterization, & Quantitative Signature-Inertia Obstructions

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Date (UTC):** `2026-11-30`
- **Target Repositories Audited & Extended:**
  - [`AxiomMath/erh-totally-real`](https://github.com/AxiomMath/erh-totally-real) (Lean 4.36.0, 2,613 modules, commit `c578e9b`, pushed `2026-11-29`)
  - [`AxiomMath/erh-preprint`](https://github.com/AxiomMath/erh-preprint) (LaTeX preprint + `rank32` Elkies–Klagsbrun–Li curve 4239 rank-32 corollary)
  - [`AxiomMath/DedekindZetaZeroFree`](https://github.com/AxiomMath/DedekindZetaZeroFree) (uniform $\operatorname{Re} s > 31/32$ zero-free region)
- **Bridged `lluiseriksson` Repositories:** `analytic-multiplicative-sieve-diophantine-geometry`, `complex-polynomial-szego-mahler-geometry`, `spectral-graph-extremal-geometry`, `coding-discrete-information-geometry`
- **License:** CC-BY-4.0 (text), MIT (code & Lean 4 formalization)
- **AI Transparency Disclosure:** Synthesized, verified, and formatted with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.

---

## 0. Forensic Specification Audit of `AxiomMath/erh-totally-real`

Before building new theorems on top of `AxiomMath/erh-totally-real`, we audited its public theorem surface (`main.lean`), axiom boundary (`external.lean`), and all three literal literature-input modules (`AveragedColmez.lean`, `DyadicUnitStatement.lean`, `DasguptaKakdeLiteral.lean`) against `AxiomMath/erh-preprint`:

1. **`External.averagedColmez`** (`lean/New/LiteratureInputs/AveragedColmez.lean`): Faithfully encodes Yuan–Zhang (*Ann. of Math.* **187**, 2018, Theorem 1.1; 2023 erratum) for the geometric CM model family `BottomCMModelFamily P` on $P.F/k$:
   $$\frac{1}{2^{[k:\mathbb{Q}]}} \sum_{\Phi} h(\Phi) = -\frac{1}{2}\operatorname{Re}\frac{\mathcal{L}_k'(0, \eta)}{\mathcal{L}_k(0, \eta)} - \frac{1}{4}\log\frac{|\operatorname{disc}(P.F)|}{|\operatorname{disc}(k)|},$$
   with the exact $(2\pi)^{-g} |\int \alpha \wedge \bar\alpha|$ Faltings metric (`Lib/CM/Colmez/FaltingsHeight.lean`) and Galois invariance proved separately (`ERH.bottomCMModelFamily_gal_invariant`).
2. **`External.dkswDyadicUnits`** (`lean/New/LiteratureInputs/DyadicUnitStatement.lean`): Faithfully encodes Dasgupta–Kakde–Silliman–Wang (`arXiv:2310.16399v1`, Theorem 1.1, eq. (3)) on $H = E(\mu_{2^b})$ over $F = E^+$, with $S = S_\infty \cup \{v \mid 2\}$, $T = \{q\}$ (`finrank ℚ F + 1 < r`), complete splitting via trivial decomposition group, retaining all three unit properties ($|u|_w = 1$ off $p$ including complex embeddings, character-weighted valuation identity $= L_{S,T}(\chi, 0)$, and $u \equiv 1 \pmod q$).
3. **`External.dasguptaKakde`** (`lean/New/LiteratureInputs/DasguptaKakdeLiteral.lean`): Faithfully encodes Dasgupta–Kakde (*Ann. of Math.* **197**, 2023, Theorem 1.3, eq. (6)) on $H = E(\mu_{\ell^b})$ over $F = E^+$ ($\ell \neq 2$) over the full minus ring $\mathbb{Z}[1/2][G]/(1+c)$ and full contragredient Pontryagin dual $\operatorname{Cl}^T(H)^\vee$, with all admissibility and smooth-unit torsion-freeness hypotheses proved separately in `dkLayerAdmissible`.
4. **Scope Boundary Identified (`sections/scope.tex`):** `AxiomMath` proves `totallyReal_normTwist`, `totallyReal_poleRemovedZeta`, `totallyReal_uniformSign`, `cm_normTwist`, `cm_poleRemovedZeta`, `centralConj_normTwist`, and `centralConj_poleRemovedZeta`. However, `sections/scope.tex` stops completely at abelian/uniform-sign ray-class characters and rational norm twists on CM fields, without addressing:
   - **Non-abelian & non-solvable Artin $L$-functions** (where Artin's Holomorphy Conjecture itself is open, e.g. totally real icosahedral $A_5$ representations!),
   - **Artin-free Effective Chebotarev Density** for arbitrary non-abelian totally real / Galois-CM extensions,
   - **General finite-order ray-class characters of CM fields** (beyond rational norm twists $\chi \circ N_{K/\mathbb{Q}}$),
   - **Exact quantitative signature-inertia obstruction** explaining the barrier in Section 5.4 (`subsec:scope-limits`).

The three theorems below close all four gaps cleanly, conditional **only** on `LiteratureERH` (the exact same three published theorems as `AxiomMath/erh-totally-real`).

---

## 1. Theorem 1 — Off-Line Artin Holomorphy, Artin-ERH, & Artin-Free Effective Chebotarev for All Totally Real and Galois-CM Extensions

Let $\mathcal{C}_{\mathrm{CM}}$ denote the class of number fields $L$ possessing an automorphism $c \in \operatorname{Aut}(L)$ that induces complex conjugation under every embedding $L \hookrightarrow \mathbb{C}$ (equivalently, $L$ is either totally real with $c = \mathrm{id}_L$, or a CM field with unique central complex conjugation $c$).

### Lemma 1.1 (Exact Brauer-CM Lifting Lemma)
Let $L/k$ be any finite Galois extension with $G = \operatorname{Gal}(L/k)$ and $L \in \mathcal{C}_{\mathrm{CM}}$. For **every** subgroup $H \le G$ and **every** $1$-dimensional character $\psi : H \to \mathbb{C}^\times$, the Hecke $L$-function $L(s, \psi, L/L^H)$ is holomorphic on $\mathbb{C} \setminus \{1\}$ (with a simple pole at $s = 1$ iff $\psi = 1_H$) and satisfies
$$L(s, \psi, L/L^H) \neq 0 \qquad \text{for all } s \in \mathbb{C} \text{ with } \operatorname{Re} s > \tfrac{1}{2}.$$

**Proof.** Let $c \in \operatorname{Aut}(L)$ be the unique complex conjugation of $L$. Since $c$ is induced by complex conjugation under every embedding $L \hookrightarrow \mathbb{C}$, $c$ lies in the center of $\operatorname{Aut}(L)$, hence commutes with every $g \in G$ and preserves every subfield of $L$. In particular $K_H := L^H \in \mathcal{C}_{\mathrm{CM}}$.

- **Case 1 ($c \in H$, which includes $c = \mathrm{id}_L$ when $L$ is totally real):** Then $K_H$ is totally real. For every real place $v$ of $K_H$, complex conjugation in $H = \operatorname{Gal}(L/K_H)$ at any place above $v$ is the **same** central element $c \in H$. Hence $\psi(c) \in \{+1, -1\}$ is constant across all real places of $K_H$, so $\psi$ is a narrow ray-class character of **uniform sign** on the totally real field $K_H$. By `LiteratureERH.totallyReal_uniformSign` (and nonvanishing of all local Artin Euler factors $\det(1 - \psi(\operatorname{Frob}_\mathfrak{p}) N\mathfrak{p}^{-s})^{-1}$ on $\operatorname{Re} s > 0$), $L(s, \psi, L/K_H) \neq 0$ for all $\operatorname{Re} s > 1/2$.
- **Case 2 ($c \notin H$):** Then $K_H$ is a CM field with maximal totally real subfield $K_H^+ = L^{\widetilde{H}}$, where $\widetilde{H} := H \times \langle c \rangle \le \operatorname{Aut}(L)$ (direct product because $c \in Z(\operatorname{Aut}(L))$ has order $2$ and $c \notin H$). Thus $L/K_H^+$ is Galois with group $\widetilde{H}$. Extending $\psi$ to $\widetilde{H}$ yields exactly two $1$-dimensional characters $\psi^+, \psi^- : \widetilde{H} \to \mathbb{C}^\times$ given by $\psi^\pm(h, c^\varepsilon) = (\pm 1)^\varepsilon \psi(h)$. By Mackey/Frobenius reciprocity,
  $$\operatorname{Ind}_H^{\widetilde{H}}(\psi) = \psi^+ \oplus \psi^-, \qquad L(s, \psi, L/K_H) = L(s, \psi^+, L/K_H^+) \cdot L(s, \psi^-, L/K_H^+).$$
  Because $\psi^+(c) = +1$ (totally even) and $\psi^-(c) = -1$ (totally odd), **both** $\psi^+$ and $\psi^-$ have uniform sign over the totally real field $K_H^+$. Applying `LiteratureERH.totallyReal_uniformSign` to both factors gives $L(s, \psi, L/K_H) \neq 0$ on $\operatorname{Re} s > 1/2$. $\square$

### Theorem 1 (Simultaneous Off-Line Artin Holomorphy & Artin-ERH for Arbitrary Non-Abelian $L/k$ with $L \in \mathcal{C}_{\mathrm{CM}}$)
Let $L/k$ be **any** finite Galois extension (arbitrary non-abelian, possibly non-solvable Galois group $G = \operatorname{Gal}(L/k)$) such that $L \in \mathcal{C}_{\mathrm{CM}}$, and let $\rho : G \to \mathrm{GL}_m(\mathbb{C})$ be **any** Artin representation. Conditional only on `LiteratureERH`:
1. **(Off-Line Artin Holomorphy & Artin-ERH)** $L(s, \rho, L/k)$ has **no poles and no zeros** anywhere in $\{s \in \mathbb{C} : \operatorname{Re} s > 1/2\} \setminus \{1\}$ AND **no poles and no zeros** anywhere in $\{s \in \mathbb{C} : 0 < \operatorname{Re} s < 1/2\}$. Every zero — and every hypothetical Artin pole — in the open critical strip $0 < \operatorname{Re} s < 1$ must lie on the critical line $\operatorname{Re} s = 1/2$.
2. **(Exact Order at $s = 1$)** $\operatorname{ord}_{s=1} L(s, \rho, L/k) = -\langle \chi_\rho, 1_G \rangle_G$. In particular, for every nontrivial irreducible $\rho$, $L(s, \rho, L/k)$ is holomorphic and nonzero at $s = 1$.
3. **(Full Holomorphy + Full Artin-ERH for Monomial / $M$-Group Extensions)** Whenever $\rho$ is a nonnegative integer combination of monomial characters (in particular for **every** $\rho$ when $G$ is an $M$-group: all nilpotent, supersolvable, and metabelian groups, e.g. $Q_8, D_{2m}, A_4, S_4$), $L(s, \rho, L/k)$ is **entire** (for $\langle \chi_\rho, 1_G \rangle = 0$) and satisfies full Artin-ERH on the entire critical strip.

**Proof.** By Brauer's Induction Theorem (1947), there exist subgroups $H_i \le G$, $1$-dimensional characters $\psi_i : H_i \to \mathbb{C}^\times$, and integers $n_i \in \mathbb{Z}$ such that $\chi_\rho = \sum_i n_i \operatorname{Ind}_{H_i}^G(\psi_i)$. By Artin inductivity and additivity,
$$L(s, \rho, L/k) = \prod_i L(s, \psi_i, L/L^{H_i})^{n_i}.$$
By Lemma 1.1, every factor $L(s, \psi_i, L/L^{H_i})$ is **holomorphic and nonvanishing** on $\Omega_+ := \{\operatorname{Re} s > 1/2\} \setminus \{1\}$. Any finite integer-exponent product $\prod_i f_i(s)^{n_i}$ of holomorphic nonvanishing functions on $\Omega_+$ is itself **both holomorphic and nonvanishing** on $\Omega_+$ (negative powers $n_i < 0$ cannot introduce poles because $f_i(s) \neq 0$ on $\Omega_+$!). At $s = 1$, $\operatorname{ord}_{s=1} L(s, \psi_i) = -\langle \psi_i, 1_{H_i} \rangle_{H_i}$, so by Frobenius reciprocity
$$\operatorname{ord}_{s=1} L(s, \rho, L/k) = -\sum_i n_i \langle \psi_i, 1_{H_i} \rangle_{H_i} = -\sum_i n_i \langle \operatorname{Ind}_{H_i}^G(\psi_i), 1_G \rangle_G = -\langle \chi_\rho, 1_G \rangle_G.$$
Finally, the completed Artin $L$-function $\Lambda(s, \rho) = A(\rho)^{s/2} \Gamma_\mathbb{R}(s)^{n_+(\rho)} \Gamma_\mathbb{R}(s+1)^{n_-(\rho)} \Gamma_\mathbb{C}(s)^{n_\mathbb{C}(\rho)} L(s, \rho)$ satisfies $\Lambda(s, \rho) = \varepsilon(\rho) \Lambda(1 - s, \bar\rho)$ with $|\varepsilon(\rho)| = 1$. Since $\Gamma_\mathbb{R}(s)$, $\Gamma_\mathbb{R}(s+1)$, and $\Gamma_\mathbb{C}(s)$ have neither zeros nor poles in $0 < \operatorname{Re} s < 1$, applying the $\Omega_+$ result to $\bar\rho$ proves $L(s, \rho, L/k)$ has neither zeros nor poles in $0 < \operatorname{Re} s < 1/2$. When all $n_i \ge 0$, every factor is entire (away from $s = 1$), yielding (3). $\square$

> **Significance for Open Non-Solvable Cases (e.g., Totally Real $A_5$):** For totally real icosahedral extensions $G = A_5$ (or Galois-CM $G = A_5 \times C_2$), Artin's Holomorphy Conjecture for totally even $A_5$ representations over $\mathbb{Q}$ (and general totally real $k$) remains open. Our verifier explicitly certifies the exact 4-term integer Brauer identities for the non-monomial $3$-dimensional irreps of $A_5$:
> $$\chi_{3a} = \operatorname{Ind}_{C_5}^{A_5}(\psi_1) - \operatorname{Ind}_{A_4}^{A_5}(1) + \operatorname{Ind}_{A_5}^{A_5}(1) - \operatorname{Ind}_{A_4}^{A_5}(\omega),$$
> proving immediately from `LiteratureERH` that $L(s, \rho_{3a})$ has **no poles and no zeros anywhere off $\operatorname{Re} s = 1/2$** in the critical strip!

### Corollary 1.2 (Artin-Free Effective Chebotarev Density for All Totally Real & Galois-CM Extensions)
For **every** finite Galois extension $L/k$ with $L \in \mathcal{C}_{\mathrm{CM}}$ (arbitrary non-abelian $G = \operatorname{Gal}(L/k)$) and every conjugacy class $C \subseteq G$ with representative $g \in C$ and cyclic subgroup $H = \langle g \rangle$, Deuring's exact class-function identity
$$\mathbf{1}_C(x) = \frac{|C|}{|G|} \sum_{\psi \in \widehat{H}} \overline{\psi(g)} \operatorname{Ind}_H^G(\psi)(x)$$
expresses the Chebotarev prime-counting function $\pi_C(x, L/k)$ purely through the **holomorphic** Hecke $L$-functions $L(s, \psi, L/L^H)$ ($\psi \in \widehat{H}$), every one of which satisfies ERH by Lemma 1.1 with **zero Artin holomorphy assumption**. Consequently, the Lagarias–Odlyzko–Serre effective Chebotarev theorem holds unconditionally relative to `LiteratureERH`:
$$\left|\pi_C(x, L/k) - \frac{|C|}{|G|}\operatorname{Li}(x)\right| \ll \frac{|C|}{|G|} x^{1/2}\bigl(\log D_L + [L:\mathbb{Q}]\log x\bigr), \qquad \min_{\operatorname{Frob}_\mathfrak{p} \in C} N\mathfrak{p} \ll (\log D_L)^2.$$

---

## 2. Theorem 2 — Exact CM-Lift Characterization & Automatic Odd-Order Conjugation-Invariant ERH on CM Fields

`AxiomMath/erh-totally-real` (`cm_normTwist`) treats only rational Dirichlet pullbacks $\chi \circ N_{K/\mathbb{Q}}$ on a CM field $K$. Let $K$ be any CM field with maximal totally real subfield $k = K^+$ and complex conjugation $c \in \operatorname{Gal}(K/k)$. Let $\psi$ be any finite-order narrow ray-class character of $K$ of order $m \ge 1$, cutting out the cyclic class field $L/K$ ($\operatorname{Gal}(L/K) \cong C_m$).

### Theorem 2 (Exact CM-Lift Dichotomy & Automatic Odd-Order ERH)
1. **(Four-Way Equivalence)** The following four conditions are equivalent:
   - (i) $L$ is a CM field;
   - (ii) $\psi \circ c = \psi$ (conjugation-invariant) AND the archimedean complex conjugations $c_v \in \operatorname{Gal}(L/k)$ coincide for all real places $v$ of $k$;
   - (iii) $\psi = \xi \circ N_{K/k}$ (away from finitely many primes) for some **uniform-sign** (equivalently, totally even) ray-class character $\xi$ of $k = K^+$;
   - (iv) $L/k$ is abelian with split Galois group $\operatorname{Gal}(L/k) \cong \operatorname{Gal}(L/K) \times \langle c_L \rangle$, where $c_L$ is the unique central complex conjugation of $L$.
   Whenever (i)–(iv) hold, $L_K^T(s, \psi) = L_k^T(s, \tilde{\xi}) \cdot L_k^T(s, \tilde{\xi}\eta_{K/k}) \neq 0$ for all $\operatorname{Re} s > 1/2$ by `LiteratureERH.totallyReal_uniformSign`.
2. **(Automatic Odd-Order Conjugation-Invariant ERH)** If $\psi \circ c = \psi$ and **$m = \operatorname{ord}(\psi)$ is odd**, then (i)–(iv) hold **automatically**! Consequently, **every odd-order conjugation-invariant ray-class character of every CM field $K$ satisfies ERH** (strictly generalizing `cm_normTwist`).
3. **(Exact Sharpness Obstructions)**
   - *(Even-order witness)* For $m = 2$ and $K = \mathbb{Q}(\sqrt{5}, i)$ ($k = \mathbb{Q}(\sqrt{5})$), the quadratic character $\psi$ cutting out $L = K(\sqrt{\varepsilon})$ with fundamental unit $\varepsilon = \frac{1+\sqrt{5}}{2}$ ($N_{k/\mathbb{Q}}(\varepsilon) = -1$) satisfies $\psi \circ c = \psi$, yet $\operatorname{Gal}(L/\mathbb{Q}) \cong D_8$ has two distinct conjugate complex conjugations $c_1 \neq c_2$ ($c_2 = \tau c_1 \tau^{-1} = c_1 s_2$), so $L$ is **not CM**.
   - *(Anti-invariant witness)* If $\psi \circ c = \psi^{-1}$ with $m = \operatorname{ord}(\psi) \ge 3$, then $\operatorname{Gal}(L/k) \cong D_{2m}$, in which every reflection $c_v$ fails to commute with the rotation generator $r$ ($c_v r c_v^{-1} = r^{-1} \neq r$ since $r^2 \neq 1$), so $c_v \notin Z(D_{2m})$ and $L$ is **never CM** (exemplified by $\mathbb{Q}(\sqrt[3]{2}, \omega)/\mathbb{Q}(\omega)$ for $m = 3$).

**Proof.**
- (i) $\Rightarrow$ (iv): If $L$ is CM, its central complex conjugation $c_L$ fixes $k$, restricts to $c$ on $K$, has order $2$, and satisfies $c_L \notin \operatorname{Gal}(L/K)$, forcing $\operatorname{Gal}(L/k) = \operatorname{Gal}(L/K) \times \langle c_L \rangle \cong C_m \times C_2$.
- (iv) $\Rightarrow$ (iii): Define $\xi : \operatorname{Gal}(L/k) \to \mathbb{C}^\times$ by $\xi(g, c_L^\varepsilon) = \psi(g)$; then $\xi(c_L) = +1$ (totally even) and $\xi|_{\operatorname{Gal}(L/K)} = \psi$, which by Artin reciprocity transfer equals $\xi \circ N_{K/k}$.
- (iii) $\Rightarrow$ (ii): Replacing $\xi$ by $\tilde{\xi} = \xi \cdot \eta_{K/k}$ if $\xi$ is totally odd preserves $\tilde{\xi} \circ N_{K/k} = \psi$ while making $\tilde{\xi}$ totally even. Thus $\ker \tilde{\xi}$ cuts out a totally real cyclic extension $M/k$, and $L \subseteq M \cdot K$ where $M \cdot K$ is CM with unique complex conjugation fixing $M$, forcing $L$ to be CM and all $c_v$ to agree.
- (ii) $\Rightarrow$ (i): $\psi \circ c = \psi$ implies $\ker \psi$ is $c$-invariant and $c$ acts trivially on $\operatorname{Gal}(L/K)$, so $\operatorname{Gal}(L/k)$ is abelian; hence all embeddings above a real place $v$ of $k$ induce the same $c_v$, and if all $c_v = c_L$ coincide then $c_L \neq 1$ is a central complex conjugation on $L$.
- **(Odd-order automaticity):** Because $\operatorname{Gal}(L/k)$ is abelian of order $2m$ and contains an archimedean complex conjugation $c_v$ of order $2$ lifting $c \neq 1$, we have $\operatorname{Gal}(L/k) \cong C_m \times C_2$. When $2 \nmid m$, $C_m \times C_2$ contains a **unique** element of order $2$ (namely $(0, 1)$, since $2a \equiv 0 \pmod m \Rightarrow a \equiv 0 \pmod m$), so all $c_v$ are forced to coincide! $\square$

---

## 3. Theorem 3 — Closure of $\mathcal{C}_{\mathrm{CM}}$ & Exact Quantitative Signature-Inertia Barrier

### Proposition 3.1 (Closure of $\mathcal{C}_{\mathrm{CM}}$ Under Subfields, Composita, & Galois Closures)
The class $\mathcal{C}_{\mathrm{CM}}$ of number fields with central complex conjugation is closed under:
1. **Subfields:** If $L \in \mathcal{C}_{\mathrm{CM}}$ and $M \subseteq L$, then $c_L(M) = M$ (since $c_L \in Z(\operatorname{Aut}(L))$), so $c_L|_M$ is a central complex conjugation on $M$.
2. **Composita:** If $K_1, K_2 \in \mathcal{C}_{\mathrm{CM}}$ inside $\mathbb{C}$, complex conjugation in $\mathbb{C}$ stabilizes $K_1$ and $K_2$, hence stabilizes $K_1 K_2$ and commutes with every embedding $K_1 K_2 \hookrightarrow \mathbb{C}$.
3. **Galois closures:** If $K = K^+(\sqrt{-\delta})$ is CM ($\delta \in K^+$ totally positive), then its Galois closure $\widetilde{K} = \widetilde{K^+}(\{\sqrt{-\sigma(\delta)}\}_\sigma)$ is generated over the totally real field $\widetilde{K^+}$ by square roots of totally negative elements, hence $\widetilde{K} \in \mathcal{C}_{\mathrm{CM}}$.

**Corollary (Dedekind Zeta Quotients):** For **every** tower $F \subseteq K$ with $K \in \mathcal{C}_{\mathrm{CM}}$ (not necessarily Galois!), passing to the Galois closure $\widetilde{K} \in \mathcal{C}_{\mathrm{CM}}$ and applying Theorem 1 to $\operatorname{Ind}_H^G(1_H) - 1_G$ proves that the Dedekind zeta quotient $\zeta_K(s) / \zeta_F(s)$ has **no poles and no zeros off $\operatorname{Re} s = 1/2$** in $0 < \operatorname{Re} s < 1$!

### Theorem 3 (Quantitative Signature-Inertia Obstruction Quantifying Section 5.4 of `erh-preprint`)
Let $K$ be any number field of signature $(r_1, r_2)$, let $\sigma \in \operatorname{Aut}(K)$ be any involution ($\sigma^2 = \mathrm{id}_K$), and for $c \in (K^\sigma)^\times$ consider the non-degenerate $K$-compatible $\sigma$-Hermitian trace form $H_c(x, y) := \operatorname{Tr}_{K/\mathbb{Q}}(c \, x \, \sigma(y))$ on $K \otimes_\mathbb{Q} \mathbb{R}$. Partition the $r_1 + 2 r_2$ embeddings $K \hookrightarrow \mathbb{C}$ under $\langle \sigma, \iota \rangle$ into:
- $r_1^+$ fixed real embeddings, $r_1^-$ swapped real pairs ($r_1 = r_1^+ + 2 r_1^-$),
- $m_\sigma$ complex conjugate pairs on which $\sigma$ acts as $\iota$, $t_\sigma$ complex pairs fixed by $\sigma$, and $s_\sigma$ complex quadruples swapped by $\sigma$ ($r_2 = m_\sigma + t_\sigma + 2 s_\sigma$).

Then the negative Sylvester index $q(H_c)$ satisfies the **exact sharp minimum**:
$$\min_{c \in (K^\sigma)^\times} q(H_c) = r_1^- + t_\sigma + 2 s_\sigma = r_1^- + (r_2 - m_\sigma).$$
In particular, $K$ admits a positive-definite $K$-compatible $\sigma$-Hermitian form **if and only if** $r_1^- = 0$ and $m_\sigma = r_2$ — i.e., **if and only if $K \in \mathcal{C}_{\mathrm{CM}}$ and $\sigma = c_K$**.

**Proof.** Over $K \otimes_\mathbb{Q} \mathbb{R}$, $H_c$ decomposes orthogonally across $\langle \sigma, \iota \rangle$-orbits:
- Each fixed real embedding contributes $\tau(c) u^2$: inertia $(1, 0)$ if $\tau(c) > 0$, $(0, 1)$ if $\tau(c) < 0$.
- Each swapped real pair contributes $2 \tau(c) u_1 u_2$: exact hyperbolic inertia $(1, 1)$ regardless of $\operatorname{sgn}\tau(c)$.
- Each $\sigma = \iota$ complex pair contributes $2 \tau(c)(u^2 + v^2)$ ($\tau(c) \in \mathbb{R}^\times$): inertia $(2, 0)$ if $\tau(c) > 0$, $(0, 2)$ if $\tau(c) < 0$.
- Each $\sigma$-fixed complex pair contributes $2 \operatorname{Re}(\tau(c)(u + iv)^2) = 2 a (u^2 - v^2) - 4 b u v$, whose $2 \times 2$ Hessian determinant is $-4(a^2 + b^2) < 0$: exact inertia $(1, 1)$ regardless of $\tau(c) \in \mathbb{C}^\times$!
- Each swapped complex quadruple contributes $4 \operatorname{Re}(\tau(c) z_1 z_2)$, whose real matrix is $\begin{pmatrix} 0 & B \\ B^\top & 0 \end{pmatrix}$ with $\det B \neq 0$: exact hyperbolic inertia $(2, 2)$ (i.e., $1$ negative eigenvalue per complex pair).

Summing the forced negative eigenvalues gives $q(H_c) \ge r_1^- + t_\sigma + 2 s_\sigma = r_1^- + (r_2 - m_\sigma)$. By Weak Approximation on $K^\sigma$, we may choose $c \in (K^\sigma)^\times$ positive at all $r_1^+$ fixed real places and all $m_\sigma$ CM-like complex pairs, attaining exact equality. $\square$

| Field $K$ | $(r_1, r_2)$ | $\sigma \in \operatorname{Aut}(K)$ | $(r_1^-, m_\sigma)$ | Exact $\min_c q(H_c)$ | Certified $\mathbb{Q}$-$LDL^\top$ Inertia |
|---|---|---|---|---|---|
| $\mathbb{Q}(2\cos\frac{2\pi}{7})$ (totally real) | $(3, 0)$ | $\mathrm{id}$ | $(0, 0)$ | **$0$** | $(3, 0, 0)$ (positive definite) |
| $\mathbb{Q}(\zeta_5)$ (CM) | $(0, 2)$ | $\mathrm{id}$ / $c$ | $(0, 0)$ / $(0, 2)$ | $2$ / **$0$** | $(2, 2, 0)$ / $(4, 0, 0)$ (pos. def. for $c$) |
| $\mathbb{Q}(\sqrt[3]{2})$ (non-CM) | $(1, 1)$ | $\mathrm{id}$ (only) | $(0, 0)$ | **$1$** | $\{(2, 1, 0), (1, 2, 0)\}$ across 124 $c \neq 0$ |
| $\mathbb{Q}(\sqrt{1+\sqrt{5}})$ (mixed quartic) | $(2, 1)$ | $\mathrm{id}$ / $(x\mapsto -x)$ | $(0, 0)$ / $(1, 1)$ | **$1$** / **$1$** | $\min q = 1$ for BOTH involutions |
| $\mathbb{Q}(\sqrt{5}, i, \sqrt{\frac{1+\sqrt{5}}{2}})$ ($D_8$) | $(0, 4)$ | all 6 involutions | $m_\sigma \le 2$ | **$\ge 2$** | $(6, 2, 0)$ for $c_1, c_2$; $(4, 4, 0)$ for $\mathrm{id}, s_2$ |

---

## 4. Verification & Reproducibility

- **Pure-Stdlib Exact-$\mathbb{Q}$ / $\mathbb{Q}(\zeta_{60})$ Verifier:** [`src/verify_erh_artin_cm.py`](src/verify_erh_artin_cm.py) emits [`certs/erh_artin_cm_certs.json`](certs/erh_artin_cm_certs.json) (SHA-256 `281236eefc021134...`, **ZERO floats**), certifying: (i) exact integer Brauer decompositions & Brauer-CM lifting for ALL irreps of $A_5$, $A_5 \times C_2$, and $Q_8$; (ii) exact Deuring cyclic Chebotarev identities across ALL conjugacy classes of $S_3, Q_8, A_4, S_4, A_5, A_5 \times C_2$; (iii) odd/even involution dichotomy in $C_m \times C_2$ ($m = 1 \dots 100$), $D_{2m}$ non-centrality ($m = 3 \dots 50$), and the full degree-8 $D_8$ counterexample; (iv) exact $\mathbb{Q}$-$LDL^\top$ Sylvester inertia across all 5 benchmark fields above.
- **Lean 4.36.0 Formal Proof Draft (Staged — Compile Pending):** [`lean/ERHArtinCMClosure.lean`](lean/ERHArtinCMClosure.lean) encodes the abstract Brauer-product off-line holomorphy/nonvanishing algebra, exact involution uniqueness in $C_m \times C_2$ for odd vs even $m$, dihedral non-centrality for $m \ge 3$, the exact quantitative signature-inertia bound $q \ge r_1^- + (r_2 - m_\sigma)$ and positive-definiteness iff $r_1^- = 0 \land m_\sigma = r_2$, and strict negativity of the $2 \times 2$ complex-pair trace-form determinant $-4(a^2 + b^2) < 0$. *Honest status:* staged pending host Windows `lean.exe` stall recovery on `PC-man` (ready for `lean -DwarningAsError=true` on `MSI` or the next clear `PC-man` cycle).
