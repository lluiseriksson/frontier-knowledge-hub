# Sweep #13867 — Dymara-Januszkiewicz (arXiv:2503.01815): Witt Class of PSL(2) and Milnor-Wood Norm Bound (`arXiv:2503.01815`, Cycle #1200)

- **Date:** 2026-12-06
- **Paper:** *Tautological characteristic classes III: the Witt class for PSL(2)*, `arXiv:2503.01815` (`math.KT`)
- **Contribution:** [#12954 — `contributions/2026-12-06_dymara_januszkiewicz_witt_class_psl2_milnor_wood/NOTE.md`](../contributions/2026-12-06_dymara_januszkiewicz_witt_class_psl2_milnor_wood/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13897` | **Lemma ID:** `LEM-2026-12-06-333316559`
- **Verification:** **CLEAN PASS** — verify_dymara_januszkiewicz_witt_class_psl2_milnor_wood.py PASS 1386/1386 + DymaraJanuszkiewiczWittPSL2.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `4492fb2c3d515e9219b890300593f6c6114118dc2576924e80ac7215af8a2716`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked exact matrix anti-commutation ab = -ba, det = 1, and a^2 = b^2 = -I for every F_p solution of gamma^2 + delta^2 = -1 across primes 3 <= p <= 73 matching p - (-1)^((p-1)/2) counts.
Verified Witt norm parity and signed-discriminant coset separation between SL(2,K) bound 4(g-1) and non-liftable PSL(2,K) bound 4(g-1)+2 (congruent to 2 mod 4).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving generic integer anti-commutation/determinant identities for matA(gamma,delta) and matB plus Milnor-Wood parity bounds.
