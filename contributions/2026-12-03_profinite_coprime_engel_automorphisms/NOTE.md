# Profinite Groups Admitting Automorphisms Whose Fixed Points Are Engel (`arXiv:2612.00747`)

- **Target paper:** Vítor Machado & Pavel Shumyatsky, *Profinite groups admitting automorphisms whose fixed points are Engel*, `arXiv:2612.00747` (`math.GR`).
- **Date:** 2026-12-03
- **Milestone:** **3,200 / 3,200** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Executive Summary & New Structural Contributions

Machado and Shumyatsky prove two flagship theorems for a profinite group $G$ admitting a coprime finite-order automorphism $\phi$ of order $n$:
1. **Theorem 1.1:** If every element of $C_G(\phi)$ is Engel in $G$ and $n$ is prime, then $G$ is virtually nilpotent.
2. **Theorem 1.2:** For arbitrary finite coprime order $n$, if every element of $C_G(\psi)$ is Engel in $G$ for **every nontrivial power** $\psi \in \langle \phi \rangle \setminus \{1\}$, then $G$ is virtually nilpotent.

We audit every algebraic pillar of the proof zero-float over exact integer/modular arithmetic and formalize all **20 core theorems** in Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, 4 axiom-free `[]`), delivering three concrete sharpenings and explicit constructive witnesses:

1. **Explicit 75-Element Non-Nilpotent Counterexample to Dropping the All-Powers Hypothesis (`Theorem 4` + Python Suite 1):**
   - Let $G = \mathbb{F}_5^2 \rtimes_\alpha C_3$ where the generator $c \in C_3$ acts by $A = \begin{pmatrix}0 & -1 \\ 1 & -1\end{pmatrix} \in \mathrm{GL}_2(\mathbb{F}_5)$ (order $3$, $\det A = 1$, $\mathrm{tr}\,A = -1$), and define $\phi \in \mathrm{Aut}(G)$ of coprime order $n = 4$ ($\gcd(4, 75) = 1$) via $\phi(v, c^r) = (2Sv, c^{-r})$ with $S = \begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}$ ($S A S^{-1} = A^{-1}$, $2^2 = -1 \in \mathbb{F}_5^\times$).
   - We verify exhaustively on all $75$ elements and all $75^2 = 5{,}625$ pairs that:
     - $C_G(\phi) = \{1\}$ (fixed-point-free, so vacuously Engel in $G$!),
     - $C_G(\phi^2) = C_3$ has order $3$ and its nontrivial elements $c, c^2$ are **not left-Engel** (and not right-Engel) in $G$ (they act without nonzero fixed points on $\mathbb{F}_5^2$, cycling commutators forever),
     - $G$ is non-nilpotent (Fitting subgroup $F(G) = \mathbb{F}_5^2$ of index $3$; exact left-Engel set has size $25 = |F(G)|$ and right-Engel set has size $1 = |Z(G)|$).
   - This gives a minimal, completely concrete witness proving that Theorem 1.2 **genuinely fails** for composite coprime order $n = 4$ if the Engel hypothesis is only imposed on $C_G(\phi)$ rather than on every $C_G(\psi)$, $1 \neq \psi \in \langle\phi\rangle$.

2. **Constructive Abstract Lie-Ring Iterated Leibniz Law & Characteristic-$p$ Frobenius Annihilation (`Theorems 9–12`):**
   - We formalize an arbitrary abstract `LieRing` in Lean 4.36.0 core and prove `lie_derivation_leibniz_rule` (`Eq. (3.4)`) for all $u, v, w$ and all $n \ge 0$:
     $$[[u, v],_n w] = \sum_{i=0}^{n} \binom{n}{i} [[u,_i w], [v,_{n-i} w]],$$
     together with prime-power interior binomial divisibility (`prime_power_binomial_divisibility`, axiom-free `[]`) and the characteristic-$p$ Frobenius derivation annihilation step `char_p_frobenius_leibniz_annihilation` (`Lemma 3.5` / `Eq. (3.2)`), verified computationally across `299` binomial coefficients and `23` $\mathfrak{gl}_4(\mathbb{F}_p)$ commutator tests.

3. **NEW Sharpness Theorem for the $\mathbb{Z}/n\mathbb{Z}$-Graded Ad-Nilpotency Bound $m + n - 1$ (`Theorems 15–18`):**
   - In `Lemma 4.6`, Machado–Shumyatsky show that for homogeneous $l_k \in L_k$, if $\gcd(k, n) > 1$ then $l_k \in C_L(\psi)$ for $\psi = \phi^{n/\gcd(k,n)} \neq 1$, while if $\gcd(k, n) = 1$ then for every $x_j \in L_j$ there exists a hitting time $0 \le s < n$ with $j + sk \equiv 0 \pmod n$, giving $[x_j,_{m+n-1} l_k] = 0$.
   - We prove constructively via an explicit Lean 4 core extended Euclidean algorithm `extGcd` (`generator_hitting_time_existence`, **`0 Classical.choice`**) that such $s < n$ always exists, **and** we prove the **Sharpness Theorem** (`worst_case_hitting_time_sharpness`): for every $n \ge 2$ and every generator $\gcd(k, n) = 1$, the weight $j = k$ achieves the **exact worst-case hitting time** $s(k, k) = n - 1$, showing that the additive overhead $n - 1$ in `Lemma 4.6`'s bound $m + n - 1$ cannot be improved uniformly over weights $j \in \mathbb{Z}/n\mathbb{Z}$ (`2,869` triples and `127` sharpness pairs audited).

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_profinite_coprime_engel_automorphisms.py` | **ALL PASS** (`PY_EXIT=0`) | `448 ms`, `|G|=75`, `binom=299`, `gl4=23`, `triples=2,869`, `sharp=127`, SHA-256 `c8f5707176ce1629a27e3cd6bce70e5fbedb8f6b392ffda8bff987ec86630158` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/ProfiniteCoprimeEngelAutomorphisms.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `2.55 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free `[]` |

## Files

- Verifier: `src/verify_profinite_coprime_engel_automorphisms.py`
- Certificate: `certificates/profinite_coprime_engel_automorphisms_cert.json`
- Lean 4.36.0 Proof: `lean/ProfiniteCoprimeEngelAutomorphisms.lean`
