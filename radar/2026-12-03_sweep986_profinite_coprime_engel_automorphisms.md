# Frontier Radar — Sweep #986: Profinite Groups with Coprime Engel Automorphisms (`arXiv:2612.00747`)

- **Date:** 2026-12-03
- **Paper:** Vítor Machado & Pavel Shumyatsky, *Profinite groups admitting automorphisms whose fixed points are Engel* ([arXiv:2612.00747](https://arxiv.org/abs/2612.00747), `math.GR`)
- **Contribution:** `#956` — [`contributions/2026-12-03_profinite_coprime_engel_automorphisms/NOTE.md`](../contributions/2026-12-03_profinite_coprime_engel_automorphisms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1009` | **Ledger ID:** `LEM-2026-12-03-14798`
- **Milestone:** **3,200 / 3,200** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`)!

## Key Verified Deliverables

1. **Explicit 75-Element Coprime Order-4 Non-Nilpotent Counterexample:** $G = \mathbb{F}_5^2 \rtimes C_3$ with $\phi = (2S, \mathrm{inv})$ ($|\phi|=4$, $\gcd(4,75)=1$, $C_G(\phi)=\{1\}$, $C_G(\phi^2)=C_3$ non-Engel, $|\mathrm{leftEngel}|=25=|F(G)|$, $|\mathrm{rightEngel}|=1=|Z(G)|$), proving necessity of the all-powers hypothesis in Theorem 1.2.
2. **Constructive Abstract Lie-Ring Iterated Leibniz Law (`Eq. 3.4`) & Char-$p$ Frobenius Derivation Annihilation (`Lemma 3.5`):** Formalized over an arbitrary `LieRing` in Lean 4.36.0 core + audited on `299` binomials and `23` $\mathfrak{gl}_4(\mathbb{F}_p)$ instances.
3. **NEW Sharpness Theorem for `Lemma 4.6` ($m+n-1$ Bound):** Proved constructive hitting-time existence via `extGcd` (`0 Classical.choice`) AND exact worst-case hitting time $s(k,k)=n-1$ for every $n\ge 2$ and $\gcd(k,n)=1$ (`2,869` triples, `127` sharpness pairs).
4. **Verification:** Pure-Python zero-float `ALL PASS` (`448 ms`, SHA-256 `c8f5707176ce1629a27e3cd6bce70e5fbedb8f6b392ffda8bff987ec86630158`) + Lean 4.36.0 `20/20` (`2.55 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free `[]`).
