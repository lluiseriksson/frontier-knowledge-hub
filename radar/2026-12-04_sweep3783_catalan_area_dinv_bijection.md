# Sweep #3783 — Zero-Float Signed-Correspondence Audit & Constructive Lean 4 Formalization of Baek–Hwang–La–Yang's Area–Dinv Bijection for $(q,t)$-Catalan Polynomials (`arXiv:2612.06069`)

- **Date:** 2026-12-04
- **Paper:** Jineon Baek, Byung-Hak Hwang, Joonhyun La & Hongseok Yang, *An area--dinv bijection for the $(q,t)$-Catalan polynomial*, `arXiv:2612.06069` (`math.CO`)
- **Contribution:** [#3682 — `contributions/2026-12-04_catalan_area_dinv_bijection/NOTE.md`](../contributions/2026-12-04_catalan_area_dinv_bijection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3806` | **Lemma ID:** `LEM-2026-12-04-333315649`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`5 ms`, SHA-256 `d1209cd53f6912d6de3bbaade367bd251739f772d0d1680db499dbee98d4678b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Constructive Signed-Correspondence Foundations (`T1`–`T14`):** Certifies the monomial order $g(q^a t^b x^c)=(c, a+b, b)$, both positive- and negative-orientation elementary unit correspondences, finite quotients $1-u^d$ ($\forall d \ge 1$), the greedy Product Rule, Remark 7.3's universal involution $I_n$ from any $(\area, \dinv)$-exchanging bijection, Garsia–Milne odd-length sign-parity termination, `lem:reduce` across all `18` partitions ($m=1..5$), both `lem:roundtrip` (a)–(b) correspondences across all $3^k$ labels ($k=1..5$), `lem:compose`, `lem:pole`, and `lem:transpose`.
2. **Complete Audit of All 5 Section 8 Worked Examples & Corollary 7.4 (`T15`–`T20`):** Independently verifies all `5` paths of $\Omega_3$, all `14` paths of $\Omega_4$, $\Omega_5$'s `4`-cycle & `(4,4)` swap vs $I_5$ (`4` fixed points + `19` 2-cycles), ALL `11/11` printed hook-label signs & weights across Examples 8.2–8.4 (`n=3, 7, 8`), and Example 8.5's counter-augmented zero-valley correspondence `(001220,(5, 6)) <-> (001100,(4, 6))` exchanging `(5,2) <-> (2,5)`.
