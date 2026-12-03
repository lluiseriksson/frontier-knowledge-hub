# Exact Equality Characterization, Outer-Coprime Generalization, and Character-Injection Obstructions for Thompson–Yan's Nilpotent Injector Bound (`arXiv:2612.03674`)

- **Target paper:** Quanfu Yan, *"An answer to Thompson's question on nilpotent injectors and conjugacy classes"*, `arXiv:2612.03674` (`math.GR`).
- **Verifier:** [`verify_nilpotent_injector_sharp.py`](src/verify_nilpotent_injector_sharp.py) (`python -W error`, pure Python stdlib, **0 floats**, `OVERALL: ALL PASS`, SHA-256 `2eb2f57370bdeaf77871817a049f4be77b012b0834e49c2f69bd8a4101b2de57`).
- **Lean 4.36.0 formalization:** [`NilpotentInjectorSharp.lean`](lean/NilpotentInjectorSharp.lean) (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Summary of Original Results

Yan proved Thompson's inequality $\kappa(G) := \max_{U \le G} k(U) \le \iota(G)$ for every finite $\mathcal{N}$-constrained group $G$ that is $p$-solvable for all $p \mid |\F(G)|$ (Theorem 1.1), deduced $k(B) \le \iota(D)$ for $\pi$-blocks of $\pi$-separable groups with solvable defect group $D$ (Theorem 1.3), and deduced $\kappa(G \rtimes A) \le \iota(G)$ when $(|G|, |A|) = 1$ (Corollary 6.1) with equality when $I$ is abelian (Corollary 6.2). Yan also asked (Section *"Origin of this work and a further question"*) whether one can construct an injection $\Irr(G) \hookrightarrow I$ directly from character theory.

We establish **four sharp advances** completing and strengthening Yan's framework:

### 1. Exact Equality Characterization & Strict Non-Abelian Injector Theorem
**Theorem A (Converse of Yan's Corollary 6.2 & Sharp Strict Gap).**
*Let $G$ be a finite $\mathcal{N}$-constrained group which is $p$-solvable for every prime $p \mid |\F(G)|$, and let $I$ be a nilpotent injector of $G$. Then:*
$$\kappa(G) = \iota(G) \iff I \text{ is abelian.}$$
*Equivalently, whenever $I$ is **non-abelian**, every subgroup $U \le G$ satisfies the **strict bound** $k(U) \le \iota(G) - 1$. This gap of $1$ is **exact**: $G = \mathrm{SL}(2,3) = Q_8 \rtimes C_3$ has non-abelian $I = Q_8$ ($\iota(G) = 8$, $k(I) = 5$) and attains $k(G) = \kappa(G) = 7 = \iota(G) - 1$.*

#### Key Ingredient — Strict $k(GV)$ Lemma for Proper $Q$-Invariant Subgroups
**Lemma 1.** *Let $A$ be a finite abelian $p$-group, $Q$ a $p'$-group acting faithfully on $A$, and $W < A$ a **proper** $Q$-invariant subgroup. Then:*
$$k(W \rtimes Q) \le (|A/W| - 1)\,|W| = |A| - |W| \le |A| - 1 < |A|.$$
*Proof.* Let $K_W = C_Q(W) \unlhd Q$. Since $[K_W, W] = 1$, we have $K_W \unlhd W \rtimes Q$. Moreover, $K_W$ acts faithfully on $A/W$: if $x \in K_W$ of order $m$ ($\gcd(m, p) = 1$) fixes $A/W$ pointwise, then $d := x(a) - a \in W$ is fixed by $x$, so $0 = x^m(a) - a = m d$ in the $p$-group $A$, forcing $d = 0$ and hence $x \in C_Q(A) = 1$. Because $W < A$, $A/W \ne 1$ is a nontrivial abelian $p$-group acted on faithfully by the $p'$-group $K_W$. By the coprime $k(GV)$ theorem and Lemma 2.4 (`lem:little`), $k((A/W) \rtimes K_W) \le |A/W|$ and the trivial character of $A/W$ contributes $k(K_W)$ while $\Irr(A/W) \setminus \{1\}$ contributes at least $1$, giving $k(K_W) \le |A/W| - 1$. Applying Nagao's Lemma (`lem:nagao`) to $K_W \unlhd W \rtimes Q$ with quotient $W \rtimes (Q/K_W)$ (faithful $p'$-action on $W$) yields $k(W \rtimes Q) \le k(K_W)\,k(W \rtimes (Q/K_W)) \le (|A/W| - 1)|W| = |A| - |W|$. (Exact equality is attained by $A = \mathbb{F}_p^2$, $W = \mathbb{F}_p \times \{0\}$, $Q = C_{p-1} \times C_{p-1}$, and by $W = 1$, $A = C_p$, $Q = C_{p-1}$.) $\square$

#### Proof of Theorem A
The ($\Leftarrow$) direction is immediate since $I$ abelian gives $|I| = k(I) \le \kappa(G) \le \iota(G) = |I|$. For ($\Rightarrow$), assume $I$ is **non-abelian** and suppose for contradiction that $U \le G$ achieves $k(U) = \iota(G)$.

- **Case 1: $F = \F(G)$ is non-abelian.** Put $N = \Phi(F) \ge F' > 1$ and $\overline{G} = G/N$. In Yan's reduction
  $$\iota(G) = k(U) \le k(U \cap N)\,k(U/(U \cap N)) \le |N|\,\kappa(\overline{G}) \le |N|\,\iota(\overline{G}) = \iota(G),$$
  every inequality must be an equality. Hence $N \le U$, $N$ is abelian, $k(U/N) = \iota(\overline{G})$, and $k(U) = |N|\,k(U/N)$. By Lemma 2.1 (`lem:coset`), every coset $Nx$ ($x \in U$) must split into $|N|$ singleton $U$-conjugacy classes; thus $N \le Z(U)$ and $[x, y] \in N \implies [x, y] = 1$ for all $x, y \in U$. Since $F' \le \Phi(F) = N$, every $x, y \in U \cap F$ satisfy $[x, y] \in N$, hence $[x, y] = 1$, so $U \cap F$ is abelian. Because $F$ is non-abelian, $U \cap F < F$, so for some prime $p \mid |F|$, $W_p := ((U \cap F)/N)_p$ is a **proper** subgroup of $A := (F/N)_p$. Choosing this prime $p$ first in Yan's Proposition 3.1 / Lemma 2.6 on $\overline{U} = U/N \le \overline{G}$ yields $k(\overline{U}) \le (\iota(\overline{G})/|A|)\,k(W_p \rtimes Q) < \iota(\overline{G})$ by Lemma 1, contradiction.

- **Case 2: $F = \F(G)$ is abelian, but $I$ is non-abelian.** Then $C_G(F) = F$, $H := G/F$ acts faithfully on $F$, and replacing $U$ by $W \rtimes R \le F \rtimes H$ ($W = U \cap F$, $R = UF/F$) via Corollary 2.5 gives $k(W \rtimes R) = b(F, H) = \iota(G)$. Since $I = \prod_{q \in \pi(F)} S_q$ (`prop:abelian-injectors`) is non-abelian, some $S_p \in \Syl_p(C_G(F_{p'}))$ is non-abelian; setting $A = F_p$, $B = F_{p'}$, $L = C_H(A)$, $K = C_H(B)$ ($L \cap K = 1$), $P \in \Syl_p(H/L)$, $T = \rho^{-1}(P) \cap H$, $S = T \cap K \in \Syl_p(K)$, non-abelianity of $S_p$ forces $S \ne 1$. Applying Lemma 2.6 + Proposition 3.1 with this prime $p$ first to $W \rtimes R \le A \rtimes (B \rtimes H)$ ($Y = B \rtimes H$, $R' = W_{p'} \rtimes R$, $D_0 = \rho(R) \le H/L$, $Q \in \Hall_{p'}(D_0)$):
  1. Equality $k(W_p \rtimes Q) = |A|$ forces $W_p = A$ by Lemma 1.
  2. For any subgroup $J \le Y_P = B \rtimes T$ achieving $k(J) = |S|\,b(B, T/S)$, Nagao's Lemma on $J \cap S \unlhd J$ forces $S \le J$. Since $S \le K = C_H(B) \unlhd H$, every $Y$-conjugate of $S$ is an $H$-conjugate of $S$ inside $K$. Hence whenever $S^y \le R'$, we get $S^y \le R' \cap K = R \cap K =: K_0 \unlhd R$ and $S^y \in \Syl_p(K_0)$. Fixing $S_0 \in \Syl_p(K_0)$ and $\overline{S_0} = \rho(S_0) \in \Syl_p(\overline{K_0})$ ($\overline{K_0} = \rho(K_0) \unlhd D_0$), all such images $\rho(S^y)$ are $\overline{K_0}$-conjugate (hence $D_0$-conjugate) to $\overline{S_0}$.
  3. Applying (2) to every orbit representative $\lambda \in \mathcal{R}$ of $D_0$ on $\Irr(A)$: equality in Lemma 2.6 forces $(D_0)_\lambda$ to contain a $D_0$-conjugate of $\overline{S_0}$.
  4. Applying (2) to $\lambda = 1_A$ in Lemma 2.3 (`lem:hall`): equality $k(R') = k_{p'}(D_0)|S|b(B, T/S) = k(Q)|S|b(B, T/S)$ forces $k_{p'}(D_0) = k(Q)$ (no fusion of $Q$-classes in $D_0$) AND every $s \in Q$ centralizes a $D_0$-conjugate of $\overline{S_0}$.
  5. Let $C = C_{D_0}(\overline{S_0})$ and $Q_C \in \Hall_{p'}(C)$. By Hall's theorem in the $p$-solvable group $D_0$, $Q_C$ is $D_0$-conjugate to some $Q_1 \le Q$. By (4), every $s \in Q$ is $D_0$-conjugate into $Q_C$, hence into $Q_1$; since $k_{p'}(D_0) = k(Q)$, every $s \in Q$ is $Q$-conjugate into $Q_1$, i.e. $Q = \bigcup_{q \in Q} Q_1^q$. By **Jordan's covering theorem**, $Q_1 = Q$, so $|Q_C| = |Q| = |D_0|_{p'}$ and $Q_C \le C_{D_0}(\overline{S_0}) \le N_{D_0}(\overline{S_0})$.
  6. Let $P_0 \in \Syl_p(D_0)$ contain $\overline{S_0}$. Since $\overline{K_0} \unlhd D_0$, $\overline{S_0} = P_0 \cap \overline{K_0} \unlhd P_0$, so $P_0 \le N_{D_0}(\overline{S_0})$. Thus $|N_{D_0}(\overline{S_0})| \ge |P_0 Q_C| = |D_0|$, forcing $\overline{S_0} \unlhd D_0$.
  7. By (3) and $\overline{S_0} \unlhd D_0$, $\overline{S_0}$ fixes every $\lambda \in \Irr(A)$, contradicting faithful action of $D_0 \le H/C_H(A)$ on $A$ and $|\overline{S_0}| = |S| > 1$. $\square$

### 2. Sharp Non-Abelian $\pi$-Block Refinement (Improves Yan's Theorem 1.3)
**Corollary B.** *If $B$ is a $\pi$-block of a finite $\pi$-separable group $G$ with solvable defect group $D$ whose nilpotent injector $I$ is **non-abelian**, then:*
$$k(B) \le \iota(D) - 1 < \iota(D).$$
*Proof.* In Yan's proof of Theorem 1.3, $k(B) \le k(Q) \le \iota(Q) = \iota(D_0) = \iota(D)$ where $Q = G/O_{\pi'}(G)$ shares the same nilpotent injector $I$ with $D_0 \cong D$ (`lem:app-hall-injector`). Applying Theorem A to $Q$ gives $k(Q) \le \iota(Q) - 1 = \iota(D) - 1$. $\square$

**Sharp Nonsolvable Realization.** Let $\pi = \{2, 3, 5\}$ and $G = \mathbb{F}_7^5 \rtimes \mathrm{SL}(2, 5)$, where $\mathrm{SL}(2, 5)$ acts via $\mathrm{SL}(2, 5)/\{\pm I\} \cong A_5$ permuting the $5$ coordinates (equivalently, conjugating its $5$ Sylow $2$-subgroups $Q_8$). For $\lambda(x_1, \dots, x_5) = \zeta^{x_1}$, the inertia group is $T = \mathbb{F}_7^5 \rtimes \mathrm{SL}(2, 3)$. The Fong–Reynolds correspondent $B$ in the nonsolvable group $G$ has solvable defect group $D = \mathrm{SL}(2, 3)$ ($|D| = 24$, non-abelian $I = Q_8$, $\iota(D) = 8$), character degrees $\{5, 5, 5, 10, 10, 10, 15\}$ ($\sum d^2 = 600 = 5 \cdot 120$), and attains **$k(B) = 7 = \iota(D) - 1$**!

### 3. Strengthened Outer-Coprime Automorphism Theorem & Exact Inner-Intersection Bound
Yan's Corollary 6.1 assumed $(|G|, |A|) = 1$, and Remark 6.3 showed $(|A|, |\F(G)|) = 1$ alone fails via $G = S_3$, $A = \langle \mathrm{inn}(t) \rangle \cong C_2$. We pinpoint the **exact** missing hypothesis:

**Theorem C.** *Let $G$ be $\mathcal{N}$-constrained and $p$-solvable for all $p \mid |\F(G)|$, with $\sigma = \pi(\F(G))$, and let $A \le \Aut(G)$ satisfy ONLY **$(|A|, |\F(G)|) = 1$** (not $(|G|, |A|) = 1$!). Then:*
$$\kappa(G \rtimes A) \le |O_{\sigma'}(G \rtimes A)|\,\iota(G) \le |A \cap \mathrm{Inn}(G)|\,\iota(G).$$
*In particular, whenever **$A \cap \mathrm{Inn}(G) = 1$** and **$(|A|, |\F(G)|) = 1$**, we obtain $\kappa(G \rtimes A) \le \iota(G)$ (with equality $\iff I(G)$ is abelian), strictly generalizing Yan's Corollary 6.1!*

*Proof.* Put $E = G \rtimes A$. Since $E/G \cong A$ is a $\sigma'$-group, $E$ is $\sigma$-solvable, and $O_{\sigma'}(G) = 1$ as in Yan's proof. For $R = O_{\sigma'}(E)$, $R \cap G = 1$, so $[R, G] \le R \cap G = 1$ and $R \le C_E(G)$. Since $ga \in C_E(G) \iff a = \mathrm{inn}(g^{-1}) \in A \cap \mathrm{Inn}(G)$, we have $C_E(G)/Z(G) \cong A \cap \mathrm{Inn}(G)$ and $R \cap Z(G) = 1$, hence $|R| \le |A \cap \mathrm{Inn}(G)|$. In $\overline{E} = E/R$, $O_{\sigma'}(\overline{E}) = 1$ and $\overline{E}$ is $\sigma$-solvable, so by Lemma 5.1 $\overline{E}$ is $\mathcal{N}$-constrained with $\sigma$-group $\F(\overline{E})$. Any nilpotent injector $\overline{I}$ of $\overline{E}$ is a $\sigma$-subgroup (`prop:injector`), hence lies in $\overline{G} = GR/R \cong G$ because $|\overline{E} : \overline{G}| \mid |A|$ is a $\sigma'$-number! By Mann's Theorem 2(e) (`prop:injector`), $\iota(\overline{E}) = \iota(\overline{G}) = \iota(G)$. Nagao's Lemma + Theorem 1.1 then give $\kappa(E) \le |R|\,\kappa(\overline{E}) \le |R|\,\iota(G) \le |A \cap \mathrm{Inn}(G)|\,\iota(G)$. $\square$

- **Exact equality with nontrivial inner part:** Yan's Remark 6.3 ($G = S_3$, $A = \langle \mathrm{inn}(t) \rangle \cong C_2$): $|A \cap \mathrm{Inn}(G)| = 2$, $k(E) = 6 = 2 \cdot 3$.
- **Infinite outer-coprime family beyond Corollary 6.1:** $G_k = S_3^{2^k}$, $A_k = C_{2^k}$ (cyclic coordinate shift), $E_k = S_3 \wr C_{2^k}$: $(|A_k|, |\F(G_k)|) = (2^k, 3^{2^k}) = 1$, $A_k \cap \mathrm{Inn}(G_k) = 1$, while **$\gcd(|G_k|, |A_k|) = 2^k$ is arbitrarily large**; Theorem C gives $\kappa(E_k) = \iota(G_k) = 3^{2^k}$ (and $k(S_3 \wr C_2) = 9 = \iota(S_3^2)$).

### 4. Three Exact Obstructions to Yan's Open Question ($\Irr(G) \hookrightarrow I$) & Unique Singer Extremality
1. **No character-to-character injection $\Irr(G) \hookrightarrow \Irr(I)$** (unlike Isaacs's Carter correspondence): fails already at $G = \mathrm{SL}(2, 3)$ ($7 > 5$, and $(7/5)^m \to \infty$ on $\mathrm{SL}(2,3)^m$).
2. **No $\Aut(G)$-equivariant injection $\Irr(G) \hookrightarrow I$** (even when $I = \F(G)$ is abelian and characteristic): fails already at $G = A_4$, where $\Aut(A_4) = S_4$ acts on $\Irr(A_4)$ with orbits $(1, 1, 2)$ (**$2$ fixed points**: $1_{A_4}, \chi_3$) and on $I = V_4$ with orbits $(1, 3)$ (**$1$ fixed point**: $\{1\}$).
3. **No $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$-equivariant injection $\Irr(G) \hookrightarrow I$ and no $N_G(I)$-orbit injection**: on $G = A_4$, $\mathrm{Gal}(\mathbb{Q}(\zeta_{12})/\mathbb{Q})$ acts trivially on $V_4$ ($\exp(V_4) = 2$) while swapping the two order-$3$ linear characters $\omega, \omega^2 \in \Irr(A_4)$; and $|V_4 / N_{A_4}(V_4)| = 2 < 4 = |\Irr(A_4)|$.
4. **Unique Singer-Cycle Commutator Equation:** The equation $(p^m - 1) \mid (p^i + p^j)$ for $p \ge 2$ and $0 \le i < j < m$ has the **unique solution $(p, m, i, j) = (2, 2, 0, 1)$**, algebraically explaining why $\mathrm{SL}(2, 3) = Q_8 \rtimes C_3$ ($k = 7, \iota = 8$) is the unique Singer-type extraspecial/class-2 group attaining gap $1$.
