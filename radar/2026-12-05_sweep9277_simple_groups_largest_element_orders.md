# Sweep #9277 — Largest Element Orders Do Not Characterize Finite Simple Groups (`arXiv:2611.37698`, Cycle #624)

- **Date:** 2026-12-05
- **Paper:** *Largest Element Orders Do Not Characterize Finite Simple Groups*, `arXiv:2611.37698` (`Finite Simple Groups, Element-Order Spectra & Landau Function`)
- **Contribution:** [#8943 — `contributions/2026-12-05_simple_groups_largest_element_orders/NOTE.md`](../contributions/2026-12-05_simple_groups_largest_element_orders/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9307` | **Lemma ID:** `LEM-2026-12-05-333315983`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 36 exact integer spectrum, 2-adic lifting-the-exponent & Landau minimal-permutation degree checks PASS (`Q9_PSP6_OMEGA7_TOP4=410_365_364_328`, `LIE_FAMILY_PSP6_OMEGA7_CHECKS`, `A324_VS_A323_C2SQ_C3POW4`); Lean 4.36.0 `SimpleGroupsLargestElementOrders.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `df2aa3fe9f4eac28dbfd26908dd72f77ed4d0f38e8e4ea93b72c195a348034a2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Arbitrarily Long Initial Order Agreement (`thm:main`, `cor:q9`):** For odd primes $p$ and $q=p^{2^k}$, $\mathrm{PSp}_6(q) \not\cong \Omega_7(q)$ share the same group order and $p'$-spectrum, agreeing on the $k$ largest orders $N/2^j > p(q^2+1)$ ($N=(q-1)(q^2+1)/2$), with $q=9$ matching on `(410, 365, 364, 328)` before splitting at $246 > 205$.
**Alternating vs Non-Simple Product Obstruction (`thm:main+`, `lem:bounds`):** Shows $|A_{324}| = |A_{323} \times C_2^2 \times C_3^4|$ (`4 * 81 = 324`) and agreement on top-3 element orders $(410D, 246D, 235D)$ via exact Landau-function bounds ($41^{47}\cdot 47^{38} < 940^{47}$, $8\cdot 82^4 < 141^4$).
**Exact Verification:** Passed `36` exact integer checks (`CERT_SHA256=df2aa3fe9f4eac28dbfd26908dd72f77ed4d0f38e8e4ea93b72c195a348034a2`) and compiled `SimpleGroupsLargestElementOrders.lean` with `THM_COUNT=20` and `BAD_AXIOMS=0` on `ovh-compute`.
