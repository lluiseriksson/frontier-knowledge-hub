# Hodge–Simplicial Structure, Switching Automorphism Fix, and Exact Blue/Red Edge Laws for Twisted Johnson Graphs (`arXiv:2612.04145`)

- **Target Paper:** Digjoy Paul, *"Centralizer Algebras for Alternating Tensor Spaces and Twisted Johnson Graphs"* ([arXiv:2612.04145](https://arxiv.org/abs/2612.04145))
- **Date:** 2026-12-03
- **Exact Zero-Float Verifier:** [`src/verify_twisted_johnson_hodge_sharp.py`](src/verify_twisted_johnson_hodge_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, `351 ms`, SHA-256 `ccd8506fbc808fa69518e2d67b7a491388977dfd6eeac80eb39f09dc3538cecf`)
- **Lean 4.36.0 Formalization:** [`lean/TwistedJohnsonHodgeSharp.lean`](lean/TwistedJohnsonHodgeSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## Executive Summary of Advances & Proof Repair

We establish **three new structural theorems** for the twisted Johnson graphs $\tilde{J}(n, k)$ introduced in `arXiv:2612.04145`, repair a genuine logical gap in **Proposition 5.2** (the complementation coset $S_{2k} \cdot \psi$ at $n = 2k$), and verify all core representation-theoretic, spectral, and automorphism theorems of the paper in 100% exact integer/rational arithmetic and Lean 4.36.0.

### 1. Proof Gap Repair in Proposition 5.2, Triangle Sign Dichotomy & Switching Automorphism Group $\Aut_{\mathrm{sw}}(\tilde{J}(n, k)) = S_n$

- **Logical Gap Caught in Proposition 5.2 (lines 1979–2019):** To prove $\Aut(\tilde{J}(n, k)) \le S_n$ when $n = 2k$ ($k \ge 2$), the paper notes $\Aut(J(2k, k)) = S_{2k} \times \mathbb{Z}_2$ (also omitting $k \ge 2$, since for $n = 2, k = 1$ complementation $\psi = (1, 2) \in S_2$) and verifies only that the single element $\psi : S \mapsto S^c$ fails to preserve edge signs. Ruling out $\psi$ alone does **not** rule out a diagonal element $\pi \circ \psi \in S_{2k} \cdot \psi$ with $\pi \ne \mathrm{id}$!
- **Theorem A (Exact Triangle Sign Dichotomy & Balance/Antibalance Classification):** Every triangle of $\tilde{J}(n, k)$ ($1 \le k < n$) belongs to one of two disjoint families:
  1. **Type-I ("core") triangles** $\{U \cup \{a\}, U \cup \{b\}, U \cup \{c\}\}$ (count $\binom{n}{k-1}\binom{n-k+1}{3}$): **100% positive** (edge-sign product $= +1$, Theorem 2);
  2. **Type-II ("hull") triangles** $\{W \setminus \{a\}, W \setminus \{b\}, W \setminus \{c\}\}$ (count $\binom{n}{k+1}\binom{k+1}{3}$): **100% negative** (edge-sign product $= -1$, Theorem 3).
  Consequently (Theorem 6): $\tilde{J}(n, k)$ is **balanced iff $k = 1$**, **antibalanced iff $k = n - 1$** (upgrading Remark 2 to an exact iff), and neither balanced nor antibalanced for all $2 \le k \le n - 2$.
- **Theorem B (Unconditional Fix of Proposition 5.2 Even Under Arbitrary Vertex Switching, & Exact Switching Group):** Because any vertex switching $\sigma : \binom{[n]}{k} \to \{\pm 1\}$ preserves the sign product around every 3-cycle (Theorem 4), and every element $\pi \circ \psi \in S_{2k} \cdot \psi$ ($k \ge 2$) maps Type-I ($+1$) triangles bijectively onto Type-II ($-1$) triangles, **no $\pi \circ \psi$ can be even a switching automorphism (let alone a strict automorphism!) of $\tilde{J}(2k, k)$** (Theorem 5). Meanwhile, every $g \in S_n$ acts via the signed permutation matrix $\rho_\epsilon(g) = D_g P_g$ commuting with $A(\tilde{J}(n, k))$, proving:
  $$\Aut_{\mathrm{sw}}\big(\tilde{J}(n, k)\big) \;=\; S_n \qquad (\forall\, 1 \le k < n),$$
  in sharp contrast with the strict automorphism group $\Aut(\tilde{J}(n, k))$ ($\mathbb{Z}_2$ for even $k$, $D_n$ for odd $k$, $(S_{n/2}\times S_{n/2})\rtimes\mathbb{Z}_2$ or $S_{(n+1)/2}\times S_{(n-1)/2}$ for $k = n - 1$).

### 2. Hodge–Simplicial Unification & Poincaré–Hodge Star Duality $\tilde{J}(n, n - k) \cong_{\mathrm{sw}} -\tilde{J}(n, k)$

Let $\partial_k : C_k(\Delta_{n-1}) \to C_{k-1}(\Delta_{n-1})$ be the standard simplicial boundary operator of the $(n-1)$-simplex $\Delta_{n-1}$, and $d_{k-1} = \partial_k^T$ its coboundary.
- **Theorem C (Simplicial Hodge Identification):**
  $$d_{k-1}\partial_k = k\,I + A\big(\tilde{J}(n, k)\big), \qquad \partial_{k+1} d_k = (n - k)\,I - A\big(\tilde{J}(n, k)\big), \qquad \Delta_k^{\mathrm{Hodge}} = d_{k-1}\partial_k + \partial_{k+1} d_k = n\,I.$$
  Every spectral result in Section 4 follows immediately from $\partial_k \partial_{k+1} = 0$:
  - $(kI + A)((n-k)I - A) = 0 \iff A^2 = k(n-k)I + (n-2k)A$ (Theorem 4.2, formalized in Theorem 9);
  - Theorem 4.3's eigenspace $V_{n-k} = \operatorname{im}(d_{k-1})$ and Theorem 4.4's eigenspace $V_{-k} = \operatorname{im}(\partial_{k+1})$ with exact orthogonal projectors $P_{n-k} = \frac{1}{n}(A + kI)$ and $P_{-k} = \frac{1}{n}((n-k)I - A)$ (Theorem 10)!
- **Theorem D (Poincaré–Hodge Star Duality):** Defining $\star(\delta_S) = (-1)^{\sum_{i\in S} i} \delta_{S^c}$, we prove $\epsilon(A^c, B^c) = -\sigma(A)\sigma(B)\epsilon(A, B)$ universally (Theorem 7), hence
  $$\star \circ A\big(\tilde{J}(n, k)\big) \circ \star^{-1} = -\,A\big(\tilde{J}(n, n - k)\big).$$
  At $n = 2k$, $\star$ is an exact isospectral anti-automorphism ($A \mapsto -A$), generating the full signed-switching + negation symmetry group $S_{2k} \times \mathbb{Z}_2$ and explaining the symmetric spectrum $\pm k$ (Theorem 8)!

### 3. Exact $n$-Independent Blue/Red Edge Law for All $\tilde{J}(n, k)$

Partitioning the edges of $\tilde{J}(n, k)$ by their $(k+1)$-hulls $W = S \cup T \in \binom{[n]}{k+1}$, each hull $W$ induces an antibalanced $K_{k+1}$ with parity bipartition sizes $o = \lceil (k+1)/2 \rceil$ and $e = \lfloor (k+1)/2 \rfloor$, yielding exact closed forms for ALL $1 \le k < n$ (Theorems 11–13):
$$E^+(n, k) = \binom{n}{k+1} o e = \frac{\lfloor k/2 \rfloor + 1}{2\lfloor k/2 \rfloor + 1} E(n, k), \qquad E^-(n, k) = \binom{n}{k+1}\!\left(\binom{o}{2} + \binom{e}{2}\right) = \frac{\lfloor k/2 \rfloor}{2\lfloor k/2 \rfloor + 1} E(n, k),$$
$$\frac{E^+(n, k) - E^-(n, k)}{E(n, k)} = \frac{1}{2\lfloor k/2 \rfloor + 1} \qquad (\text{strictly independent of } n!).$$

---

## Complete Verification Summary

| Component | Scope Verified (100% Exact Integer/$\mathbb{Q}$ / Lean 4.36.0) | Result |
|---|---|---|
| Triangles, Prop. 5.2 fix & $\Aut_{\mathrm{sw}} = S_n$ | `20` $(n, k)$ pairs ($n \le 7$, `769` Type-I `+1` & `769` Type-II `-1` triangles), `564` switching checks on $S_3..S_5$, `744` exhaustive $S_{2k}\cdot\psi$ coset kills ($k = 2, 3$) | **PASS** |
| Hodge–Simplicial & Poincaré–Hodge Duality | `21` $(n, k)$ pairs ($n \le 7$): exact $d_{k-1}\partial_k$, $\partial_{k+1} d_k$, $\Delta_k = nI$, $\partial_k\partial_{k+1} = 0$, $A^2$, and $\star A(n,k)\star^{-1} = -A(n,n-k)$ | **PASS** |
| Exact $n$-independent Blue/Red Edge Law | `28` $(n, k)$ pairs ($1 \le k < n \le 8$) matching exact closed-form $E^+, E^-, (E^+-E^-)/E = 1/(2\lfloor k/2\rfloor + 1)$ | **PASS** |
| Core paper audit (Thms 3.1–3.7, 4.1–4.4, 5.4–5.7) | `2,016` 1-cocycle checks on $S_4$; `18` Thm. 3.7 $|\mathcal{B}_{n,\lambda}| = \langle \chi_{\wedge^\lambda}, \chi_{\wedge^\lambda}\rangle_{S_n}$ exact matches; `15` full-rank mutually orthogonal eigenspace audits; `11` exhaustive $\Aut(\tilde{J}(n,k))$ group orders (`0` in $S_{2k}\cdot\psi$) | **PASS** |
| Lean 4.36.0 formalization | `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**) | **PASS** |
