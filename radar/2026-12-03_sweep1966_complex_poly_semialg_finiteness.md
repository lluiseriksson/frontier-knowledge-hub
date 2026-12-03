# Sweep #1966 — Semialgebraic Finiteness of Complex Polynomials (`arXiv:2611.40157`)

- **Date (UTC):** 2026-12-03T21:22:23Z
- **Contribution:** `#1910` (`contributions/2026-12-03_complex_poly_semialg_finiteness/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1989` / `LEM-2026-12-03-333315602`
- **Paper:** Samuel Martins, *Finiteness theorems for polynomials with complex coefficients* (`arXiv:2611.40157`, `math.AG` / `math.CV`).
- **Verification:** Pure-stdlib zero-float exact Sylvester/Weierstrass/$\mathbb{Q}[i]$ Python (`197 ms`, `OVERALL: ALL PASS`, SHA-256 `816c3a8fe862ffe4395deb510a8de9e48022f3d16a0718a3f54dc692bee8de34`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **NEW Closed-Form Discriminant Chain & Exceptional Set Resolution for Remark 6.9 (`T7`–`T12`):** Computed exact closed-form $\operatorname{Disc}_{x_2}(P_2) = 27^{12d-2}(3d)^{6d}16^{3d} t^{18d}(1-4t^6)^{3d-1} x_1^{12d-2}$ for the Fernandes–Sampaio–Silva family $f_t(x,y) = x^3 - 3t^2 x y^{2d} + y^{3d}$ (verified via exact Bareiss Sylvester determinants up to $35\times 35$); separated Lemma 3.1's 7-point $A=I_2$ locus $E_{I_2} = \{0\} \cup \{4t^6=1\}$ from the true 6-point non-isolated bifurcation locus $E_{\min} = \{4t^6=1\}$, proving $t=0$ is a spurious projection artifact with identical Milnor number $\mu = 6d-2$.
  2. **NEW Sharp Isobaric Degree-Growth Bound & Quadratic Fixed-Point Theorem for Lemma 3.1 (`T2`–`T6`):** Proved $\deg \operatorname{Disc}_{x_i}(P) \le (2k-2)D - k(k-1) \le D(D-1)$ (sharp at $k=D$), quadratic fixed point $B(2, s) = 2$ for ALL $s \ge 0$ (zero degree blow-up in arbitrary dimension $n$), and double-exponential bound $B(d, s) \le d^{2^s}$.
  3. **Full Audit & 5 Concrete Errata:** Exact formal Weierstrass Preparation to $O(a^{10})$, $S_3/S_4$ Whitney interpolation invariance over $\mathbb{Q}[i]$, Fukui parity separation $3 \in A(x^2+y^2) \setminus A(x^2)$, plus 5 rigor findings (`Lem. 3.1` non-emptiness, `Lem. 4.2` `u->su` typo, constant-multiplicity & Bochnak–Coste–Roy Thm. 2.4.5 omissions, 3 uncited refs).
