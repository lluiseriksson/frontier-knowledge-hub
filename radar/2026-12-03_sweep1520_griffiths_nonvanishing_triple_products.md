# Sweep #1520 — Griffiths Non-Vanishing in Triple Products of Curves (`arXiv:2612.00332`)

- **Date:** 2026-12-03 | **Node:** `msi-knowledge-scout` | **Contrib:** `#1474` | **OPP:** `OPP-2026-12-03-1543` | **LEM:** `LEM-2026-12-03-333315590`
- **Paper:** Ari Shnidman & Naomi Sweeting, *Griffiths non-vanishing in families of triple products of curves* (`arXiv:2612.00332`, `math.AG` / `math.NT`)
- **Contribution Dir:** `contributions/2026-12-03_griffiths_nonvanishing_triple_products/`
- **Verification:** Pure-stdlib zero-float exact rational verifier (`OVERALL: ALL PASS`, `217 ms`, SHA-256 `7d6c9cbbb4ed5b04702a106d1684306f0a957f5c0d51b5648c771f9c0505c13d`) + **20/20** zero-dep Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.36 s`).

## Highlights
1. **NEW Exact Closed-Form Theorem for $K_4(t, s, s, s)$:** Proved symbolically over $\mathbb{Z}[t,s]$ (`T1`–`T11`) that $(\wedge^{2,1} N(t,s,s,s)) \cdot v(t,s) = (3t+s)^2 t\,\mathrm{Cer}_0$, yielding $o_2(K_4(t,s,s,s)) = ((3t+s)/\gcd(t,s))^2$ and $o_1(\Delta_0) = 2((3t+s)/\gcd(t,s))^2$ — a constructive quantitative proof of `Lemma 3.1` for $d=4$ verified on 64 $(t,s)$ pairs + 18 non-uniform tuples.
2. **Strict Sharpening of `Prop. 4.5` (`8 -> 16`) & `Lem. 4.6`/`Cor. 4.7` (`1+8Z_2 -> 1+16Z_2`):** Verified exact $9\times 9$ SNF $(1^4, 4^4, 32)$ and applied the Universal Doubling Law ($o_1(\Delta_0) = 2 o_2(\mathrm{Cer}_0) = 32 \implies \mathrm{ord}(2\Delta_0) = 16$, `T12`).
3. **Repair of Two Proof Bugs in `Lemma 3.1` (`lines 401–405`):** Audited the sign error in $(b_{01}-b_{03}) \wedge b_{13}$ (`T14`) and invalid dropping/projection; supplied a 1-line linear functional $\Phi$ (`T13`) and universal syzygy $\sum (b_{0i}-b_{0j}) \wedge b_{ij} = 0$ (exact rank $\binom{d-1}{2}-1$ for $d=4..7$).
4. **Magma-Free $S_4$ Plethysm & $S_4$-Quartic Identities (`T15`–`T20`):** Verified $\dim(\wedge^3 W)^{S_4} = 1$, $\dim(\mathbb{S}_{(2,1)} W)^{S_4} = 0$, $C_t(x,y,-x-y) = t(x^2+xy+y^2)^2$, $C_0$ 4-line factorization, $E_t \cong E_u$ at $t=1-u$, and 4 additional manuscript typos (`Def. 1.1`, `Lem. 3.1` dim/indexing, `Prop. 3.5`, `Thm. A`).
