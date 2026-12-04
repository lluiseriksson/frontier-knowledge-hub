# Sweep #2871 — Unified Linear/Unitary Prime-Power-Index Extensions, Fixed-Characteristic Unboundedness & Exact $G_0$ Separation (`arXiv:2612.04755`)

- **Date:** 2026-12-04
- **Paper:** Fang Bian & Yong Yang, *Almost simple groups with identical character degree multisets*, `arXiv:2612.04755` (`math.GR`)
- **Contribution:** [#2796 — `contributions/2026-12-04_almost_simple_iso_group_algebras/NOTE.md`](../contributions/2026-12-04_almost_simple_iso_group_algebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2894` | **Lemma ID:** `LEM-2026-12-04-333315627`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`35 ms`, SHA-256 `d39efadc745ecc64404e9f796bf161a72f6c33f0388801dc5204e26e3fbd9cbe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free).

## Key Advances
1. **NEW Unified Linear & Unitary Prime-Power-Index Theorem:** Extends Theorem 1.1 of `arXiv:2612.04755` from $p \equiv 1 \pmod \ell$, index $\ell$, $\mathrm{PSL}_\ell(p^\ell)$ to **arbitrary primes $p \ne \ell$** ($e = \mathrm{ord}_\ell(p)$), **arbitrary prime-power index $\ell^k$**, and **both linear $\mathrm{PSL}_\ell(p^{e\ell^k})$ and unitary $\mathrm{PSU}_\ell(p^{(e/2)\ell^k})$** (via exact Singer-norm surjectivity $\gcd((q^\ell-1)/(q-1), q+1)=1$), with exact counts $N^+(\ell,p)=(\ell-1)/\mathrm{lcm}(e,2)$ and $N^-(\ell,p)=(\ell-1)/e$ (verified on `36` explicit $\mathrm{Out}(S)$ groups).
2. **Fixed-Characteristic Unboundedness ($p = 2, 3, \dots$) & Order Reductions:** Removes growing characteristic in Corollary 1.2 (`p=2`: $\ell=17,31,43,127,257,8191$ giving up to `315` groups; $\mathrm{PSU}_7(13^7)$ beats $\mathrm{PSL}_7(29^7)$ by `274x` in field size and `$>10^{117}$` in group order; $\mathrm{PSL}_{13}(3^{39})$ beats $\mathrm{PSL}_{13}(53^{13})$ by `6,424x`).
3. **Exact $G_0$ Separation ($k(G_0) - k(G_a) = \ell^{k-1}(\ell^2-1)$ at $d_0^\varepsilon(\ell,q)$) + Infinite Kourovka 20.38 Family** ($\mathrm{PSL}_2(p^2)$ for all odd $p \ge 5$, exact failure at $p=3$) + direct matrix exhaustion of `20,160` elements of $\mathrm{PSL}_3(4)$.
