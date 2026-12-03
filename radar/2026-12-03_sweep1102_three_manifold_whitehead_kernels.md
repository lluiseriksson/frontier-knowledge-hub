# Frontier Radar — Sweep #1102: Three-Manifold Groups, Perfect Kernels & Whitehead's Asphericity Question (`arXiv:2612.00596`)

- **Date:** 2026-12-03
- **Paper:** S. V. Ivanov (UIUC), *Three-manifold groups, perfect kernels and Whitehead's asphericity question* ([arXiv:2612.00596](https://arxiv.org/abs/2612.00596), `math.GT`/`math.AT`/`math.GR`)
- **Contribution:** `#1067` — [`contributions/2026-12-03_three_manifold_whitehead_kernels/NOTE.md`](../contributions/2026-12-03_three_manifold_whitehead_kernels/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1125` | **Ledger ID:** `LEM-2026-12-03-14808`
- **Running Total:** **3,400 / 3,400** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **NEW Universal Integral Matrix Homomorphism Family $\varphi_m : G(2, 3, m) \twoheadrightarrow \mathrm{SL}(2, \mathbb{Z}/m\mathbb{Z})$ (`T1`–`T6`):** Proved over $\mathbb{Z}$ that $A, B, C \in \mathrm{SL}(2, \mathbb{Z})$ satisfy $A^2 = B^3 = ABC = -I$, $AB = T$, and $C^k = (-1)^k[[1,-k],[0,1]]$, universally certifying surjective finite quotients for EVERY odd $m \ge 3$ (settling the BDS 1983 open case $G(2,3,7) \twoheadrightarrow \mathrm{PSL}(2,7)$ order `168` and all Brieskorn homology spheres $\Sigma(2,3,6k \pm 1)$), plus Lean-kernel axiom-free `[]` witness $G(2,3,7) \twoheadrightarrow \mathrm{PSL}(2,13)$ order `1,092`.
2. **NEW Complete Signed Perfectness Dichotomy (`Cor. 6.9`, `T7`–`T12`, `T20`):** Proved over ALL $(m,n,p) \in \mathbb{Z}^3$ with $|m|,|n|,|p| \ge 2$ that $G(m,n,p)$ is perfect **iff** $\{m,n,p\} \in \{\{2,3,5\}, \{2,3,7\}\}$, with every negative-entry triple having $|\det M_1| \ge 4$; contrasted with **NEW infinite quadratic perfect family** $H(p+1, p^2+p\pm 1, p)$ in Family 2 (plus explicit $\mathrm{PSL}(2,q)$ witnesses for `(3,7,2)->168`, `(4,11,3)->660`, `(5,7,3)->12180`, `(4,13,3)->1092`), and proved $(2,2,1)$ is the unique infinite cyclic member of Family 2.
3. **Zero-GAP Felsch Todd–Coxeter Spherical Enumeration (`T13`):** Verified all finite spherical members of both families ($4k$, `24`, `48`, `120`) and the exact order-deficit identity $|G|(mn+np+pm-mnp) = 4mnp$.
4. **Core Machinery (`T14`–`T19`):** Formalized `Prop. 3.2` unimodular abelianization isomorphism, `Prop. 3.4` block-diagonal unimodularity closure, `Prop. 3.5` Mayer–Vietoris descent rank, `Lemma 4.4` boundary Euler parity ruling out $\mathbb{RP}^2$, `Prop. 5.1` change-of-coefficients block-triangular injectivity equivalence, and `Thm. 6.13 / Cor. 6.14` graph-of-groups Betti trichotomy.
5. **Verification:** Python `ALL PASS` (`1222 ms`, SHA-256 `b86296b73d2e1927d77afc9344d0b804edd24996c722ec3199508291e0ea460c`) + Lean 4.36.0 `20/20` (`5.43 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free `[]`).
