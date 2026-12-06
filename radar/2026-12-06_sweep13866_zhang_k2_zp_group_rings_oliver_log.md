# Sweep #13866 — Zhang (arXiv:2503.00773): K_2 of Z/p^s Z Group Rings and Extended Oliver Logarithm (`arXiv:2503.00773`, Cycle #1199)

- **Date:** 2026-12-06
- **Paper:** *Computations of $K_2$ for certain $\mathbb{Z}/p^s\mathbb{Z}$-algebras and the extension of Oliver's logarithm*, `arXiv:2503.00773` (`math.KT`)
- **Contribution:** [#12953 — `contributions/2026-12-06_zhang_k2_zp_group_rings_oliver_log/NOTE.md`](../contributions/2026-12-06_zhang_k2_zp_group_rings_oliver_log/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13896` | **Lemma ID:** `LEM-2026-12-06-333316558`
- **Verification:** **CLEAN PASS** — verify_zhang_k2_zp_group_rings_oliver_log.py PASS 369/369 + ZhangK2GroupRingsOliverLog.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `96da15b68d0fea0b1df13f83edbd03e770a29841104070e13fcbbce4fc3fcc3e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact matching between Theorem 1-2 tensor exponents sum min(s-1, v_p(i)) and Theorem 4 Euler-totient sums across primes p in {2,3,5} and s in {2..5}.
Checked HC_1(Z_p[G]) = bigoplus_{g in G} G/<g> p-exponent formula (p^n - 1)/(p - 1) on C_{p^n} and direct group counts on C_p x C_p and C_4 x C_2.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving k2SummandExp bounds/monotonicity, geometric cyclic HC_1 identity, and Frobenius lift Phi ring homomorphism laws on (Z/m Z)[C_2].
