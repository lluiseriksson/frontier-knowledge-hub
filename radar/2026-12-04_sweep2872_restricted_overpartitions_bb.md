# Sweep #2872 — Mod-8 Lifting, Ring-Class-Field Classification of $\mathrm{op}^{[1]}_1(4n)\equiv 0\pmod 4$ Primes & Odd-Index Dissections (`arXiv:2612.05407`)

- **Date:** 2026-12-04
- **Paper:** Jing Jin, Olivia X. M. Yao & Shi Meng Zhao, *Congruences and residue distributions for two restricted overpartition functions of Banerjee and Bringmann*, `arXiv:2612.05407` (`math.NT`)
- **Contribution:** [#2797 — `contributions/2026-12-04_restricted_overpartitions_bb/NOTE.md`](../contributions/2026-12-04_restricted_overpartitions_bb/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2895` | **Lemma ID:** `LEM-2026-12-04-333315628`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`8723 ms`, SHA-256 `524fabd5fa8a1e9597eb6365b2cf6768ab81a33dce63e9db527e38e729804986`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).

## Key Advances
1. **NEW Theorem A (Complete Mod-8 Lifting of Banerjee–Bringmann Conjecture 4.2 & Corollaries 1.2–1.3):** Proves zero-exception $\mathrm{op}^{[2]}_1(2p^2n+\frac{p^2-1}{4}+2pk)\equiv 4G(\cdot)\pmod 8$ for ALL primes $p\equiv 3, 7\pmod 8$, exact mod-8 criterion for $p\equiv 5\pmod 8$, and exact $\Omega_1(s)$ refinement separating residues `2, 6, 4, 0` mod `8` for $p\equiv 1\pmod 8$.
2. **NEW Theorem B (Complete IFF Classification of Mod-4 Congruence Primes for $\mathrm{op}^{[1]}_1(4n)$):** Proves $\mathrm{op}^{[1]}_1(4p^2n+\frac{p^2-1}{2}+4pk)\equiv 0\pmod 4$ holds $\forall n\ge 0, 1\le k<p$ **iff** either $p\equiv 13, 23\pmod{24}$ (individual vanishing) OR **$p\equiv 1, 17\pmod{24}$ with $R_8(p)+R_{24}(p)=1$** (ring-class-field cancellation via multiplicative parity homomorphism $\chi(x+2w\sqrt{-d})=w\bmod 2$: $p=17,89,97,233,281,313,337,\dots$ vs failures $41,73,113,137,193,\dots$), plus conditional mod-$3p^2$ family for $p\equiv 5,7\pmod{24}$ with $8n+1\equiv 2\pmod 3$.
3. **NEW Theorem C (Exact Dissections of Unanalyzed Progressions):** $\mathrm{op}^{[2]}_1(2n+1)/2 \equiv [q^n](\psi(q)\psi(q^4)+C(q)/\psi(q))\pmod 2$ and $\mathrm{op}^{[1]}_1(4n+1)/4 \equiv [q^{n-1}](\psi(q^4)A_3(q)/2)\pmod 2$, certified through $N=760$.
