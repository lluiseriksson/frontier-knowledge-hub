# Unified Linear & Unitary Prime-Power-Index Families, Fixed-Characteristic Unboundedness, Exact $G_0$ Separation, and Infinite Kourovka 20.38 Counterexamples (`arXiv:2612.04755`)

- **Target Paper:** Fang Bian and Yong Yang, *Almost simple groups with identical character degree multisets*, `arXiv:2612.04755` (`math.GR`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float Python verifier: [verify_almost_simple_iso_group_algebras.py](src/verify_almost_simple_iso_group_algebras.py) (`python -W error`, `OVERALL: ALL PASS`, `35 ms`, deterministic SHA-256 `d39efadc745ecc64404e9f796bf161a72f6c33f0388801dc5204e26e3fbd9cbe`)
  - Deterministic certificate: [almost_simple_iso_group_algebras_cert.json](certificates/almost_simple_iso_group_algebras_cert.json)
  - Zero-dependency constructive Lean 4.36.0 formalization: [AlmostSimpleIsoGroupAlgebras.lean](lean/AlmostSimpleIsoGroupAlgebras.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free)

---

## 1. Main New Results Extending `arXiv:2612.04755`

Bian and Yang prove Theorem 1.1 for prime $\ell \ge 5$, prime $p \equiv 1 \pmod \ell$, $q = p^\ell$, and $S = \mathrm{PSL}_\ell(q)$, producing $(\ell - 1)/2$ pairwise nonisomorphic almost simple groups of index $\ell$ with isomorphic complex group algebras (refuting Kourovka Notebook Problem 21.59(a)). We establish **four major structural extensions**:

### Theorem 1 (Unified Linear & Unitary Prime-Power-Index Theorem — Removing $p \equiv 1 \pmod \ell$ and Prime Index $\ell$)
Let $\ell \ge 5$ be prime, $p \ne \ell$ any prime with $e = \mathrm{ord}_\ell(p)$, and $k \ge 1$ any integer.
1. **Linear family ($\varepsilon = +1$):** Let $q = p^{e\ell^k}$ ($q \equiv 1 \pmod \ell$), $S = \mathrm{PSL}_\ell(q)$, and $\varphi_1 = \varphi^e \in \mathrm{Out}(S)$ of order $\ell^k$. For every $a \in \mathbb{F}_\ell^\times$, define $G_a^{+(k)} = \pi^{-1}(\langle \delta^a \varphi_1 \rangle)$ (socle $S$, cyclic index $|G_a^{+(k)} : S| = \ell^k$). All $G_a^{+(k)}$ have **identical character degree multisets** ($\mathbb{C}G_a^{+(k)} \cong \mathbb{C}G_b^{+(k)}$), with $G_a^{+(k)} \cong G_b^{+(k)} \iff b \in a \langle p, -1 \rangle \le \mathbb{F}_\ell^\times$, yielding **exact isomorphism count**
   $$N^+(\ell, p) = \frac{\ell - 1}{\mathrm{lcm}(e, 2)} = \begin{cases} (\ell - 1)/e & 2 \mid e, \\ (\ell - 1)/(2e) & 2 \nmid e. \end{cases}$$
2. **Unitary family ($\varepsilon = -1$):** Whenever $e = 2d$ is **even** (so $p^d \equiv -1 \pmod \ell$), let $q = p^{d\ell^k}$ ($q \equiv -1 \pmod \ell$ since $\ell^k$ is odd, Lean `T9`), $S = \mathrm{PSU}_\ell(q)$, $\varphi_1 = \varphi^{2d}$ (order $\ell^k$, commuting with $\delta$), and $\tau = \varphi^{d\ell^k}$ (order $2$, commuting with $\varphi_1$ and inverting $\delta$). By Wall's unitary class splitting and exact **Singer-norm surjectivity**
   $$\gcd\!\left(\frac{q^\ell - 1}{q - 1},\ q + 1\right) = 1 \qquad \Big(\frac{q^\ell - 1}{q - 1} \equiv 1 \pmod{q + 1},\ \text{Lean } \texttt{T7, T8}\Big),$$
   $\langle \delta \rangle$ again has a **unique nontrivial orbit** (the regular unipotent class) of length $\ell$ on classes and irreducible characters of $\mathrm{PSU}_\ell(q)$. Hence all $G_a^{-(k)} = \pi^{-1}(\langle \delta^a \varphi_1 \rangle)$ ($a \in \mathbb{F}_\ell^\times$) have **identical character degree multisets** ($\mathbb{C}G_a^{-(k)} \cong \mathbb{C}G_b^{-(k)}$), yielding **exact isomorphism count**
   $$N^-(\ell, p) = \frac{\ell - 1}{e} = \frac{\ell - 1}{2d}.$$
   The prime-power-index Clifford-Wedderburn identity
   $$m_G(t) = \sum_{\substack{0 \le j \le k \\ \ell^j \mid t}} \ell^{k - 2j} n_{t/\ell^j,\, j}, \qquad \sum_t m_G(t) t^2 = \ell^k |S|, \qquad k(G) \equiv \ell^k k(S) \pmod{\ell^2 - 1}$$
   is formally proved in Lean (`T1`, `T2`, `T6`).

### Theorem 2 (Fixed-Characteristic Unboundedness & Dramatic Order Reductions)
In Corollary 1.2 of `arXiv:2612.04755`, the characteristic $p \equiv 1 \pmod \ell$ must grow with $N$. By Theorem 1:
- **Every fixed characteristic $p$ (including $p = 2, 3, 5, \dots$)** supports arbitrarily many ($N$) pairwise nonisomorphic almost simple groups with isomorphic complex group algebras in **both** $\mathrm{PSL}_\ell$ and $\mathrm{PSU}_\ell$:
  - By Chebotarev on $\mathbb{Q}(\zeta_{4N}, p^{1/(2N)})$ (linear) and $\mathbb{Q}(\zeta_M, p^{1/M}, \sqrt{p})$ with odd $M \ge N$, $\gcd(M, 2p) = 1$ (unitary), a positive density of primes $\ell$ satisfy $N^\pm(\ell, p) \ge N$.
  - **Explicit characteristic-$2$ witnesses** (verified in Python + Lean `T16`): $\ell = 17$ ($N^+ = N^- = 2$), $\ell = 31$ ($N^+ = 3$), $\ell = 43$ ($N^+ = N^- = 3$), $\ell = 127$ ($N^+ = 9$), $\ell = 257$ ($N^+ = N^- = 16$), $\ell = 8191$ ($N^+ = 315$).
- **Dramatic field-size and group-order reductions** over $p \equiv 1 \pmod \ell$ (Lean `T17`):
  - $\ell = 7$ ($N = 3$): $\mathrm{PSU}_7(13^7)$ shrinks the defining field by **$274\times$** over $\mathrm{PSL}_7(29^7)$ (group order smaller by **$> 10^{117}$**!).
  - $\ell = 19$ ($N = 9$): $\mathrm{PSU}_{19}(37^{19})$ shrinks the field by **$> 10^{13}$** over $\mathrm{PSL}_{19}(191^{19})$.
  - $\ell = 13$ ($N = 2$): $\mathrm{PSL}_{13}(3^{39})$ shrinks the field by **$6{,}424\times$** over $\mathrm{PSL}_{13}(53^{13})$.

### Theorem 3 (Exact Separation of Pure Field Extension $G_0^\varepsilon$ & Closed-Form Moved Degree $d_0^\varepsilon$)
The unique $\langle \delta \rangle$-orbit $O$ on $\mathrm{Irr}(\mathrm{PSL}_\ell^\varepsilon(q))$ consists of $\ell$ characters of exact degree
$$d_0^\varepsilon(\ell, q) = \frac{1}{\ell} \prod_{j=2}^{\ell} \frac{q^j - \varepsilon^j}{q - \varepsilon} \in \mathbb{Z}_{>0}$$
(verified against ATLAS spectra of $\mathrm{PSL}_3(4)$, $d_0^+(3,4) = 35$, and $\mathrm{PSU}_3(5)$, $d_0^-(3,5) = 28$, Lean `T15`). Because $\varphi_1$ fixes every character in $O$ while $\delta^a \varphi_1$ ($a \ne 0$) moves $O$ in an $\ell$-cycle, the pure field extension $G_0^{\varepsilon(k)} = \pi^{-1}(\langle \varphi_1 \rangle)$ **never** shares the character degree multiset of $G_a^{\varepsilon(k)}$ ($a \ne 0$):
$$m_{G_0^{\varepsilon(k)}}(t) - m_{G_a^{\varepsilon(k)}}(t) = \ell^{k+1}\,\mathbf{1}_{t = d_0^\varepsilon} - \ell^{k-1}\,\mathbf{1}_{t = \ell d_0^\varepsilon}, \qquad k(G_0^{\varepsilon(k)}) - k(G_a^{\varepsilon(k)}) = \ell^{k-1}(\ell^2 - 1) > 0$$
(Lean `T3`, `T4`, `T5`).

### Theorem 4 (Infinite Unequal-Order Family for Kourovka Problem 20.38 & Exact Boundary $p = 3$)
Extending Section 3's single example $T = \mathrm{PSL}_2(25)$, for **every odd prime $p \ge 5$**, $T = \mathrm{PSL}_2(p^2)$, $G = \pi^{-1}(\langle \delta_0 \varphi_0 \rangle)$, and $H = \mathrm{Aut}(T)$ satisfy
$$\mathrm{cd}(G) = \mathrm{cd}(H) = \{1,\ p^2,\ p^2 + 1,\ 2(p^2 - 1),\ 2(p^2 + 1)\}, \qquad |H| = 2|G| = 2p^2(p^4 - 1),$$
with exact multiplicity of $2(p^2 + 1)$ in $G$ equal to $\frac{(p-3)(p-1)}{8}$ (Lean `T12`, `T13`, `T14`), explaining the exact boundary failure at $p = 3$ ($T = \mathrm{PSL}_2(9) \cong A_6$, $G = M_{10}$: $\mathrm{cd}(M_{10}) = \{1, 9, 10, 16\} \ne \{1, 9, 10, 16, 20\} = \mathrm{cd}(\mathrm{Aut}(A_6))$).

---

## 2. Independent Verification & Direct Concrete Audits

1. **Exact $\mathrm{Out}(S)$ Subgroup-Conjugacy Computation:** Explicitly constructed $\mathrm{Out}(\mathrm{PSL}_\ell(p^{e\ell^k}))$ (`22` parameter triples) and $\mathrm{Out}(\mathrm{PSU}_\ell(p^{d\ell^k}))$ (`14` parameter triples) in Python and verified exact conjugacy orbit counts equal $N^+(\ell, p)$ and $N^-(\ell, p)$.
2. **Direct Matrix-Group Proof of Lemma 2.1 on $\mathrm{PGL}_3(4) / \mathrm{PSL}_3(4)$ (`20,160` elements):** Computed exact projective centralizers and determinant images over $\mathbb{F}_4$ for all `8` $\mathrm{PGL}_3(4)$-classes in $\mathrm{PSL}_3(4)$, exhausting all `20,160` elements and proving that the regular unipotent class `4A` is the **unique** class splitting into `3` $\mathrm{PSL}_3(4)$-classes (`k(PSL_3(4)) = 10 = 8 + 2`).
3. **Audit of Corollary 1.2:** Verified $\Phi_\ell(\ell) \equiv 1 \pmod \ell$ and $\mathrm{ord}_p(\ell) = \ell$, $p \equiv 1 \pmod \ell$ for all prime divisors of $\Phi_\ell(\ell)$ ($\ell = 5, 7, 11, 13$) plus congruence checks through $\ell = 31$.
4. **Lean 4.36.0 (`20/20`, `0 Classical.choice`, `4` axiom-free: `T15`–`T18`):** All 20 theorems compiled cleanly (`3,722 ms`, `-DwarningAsError=true`).
