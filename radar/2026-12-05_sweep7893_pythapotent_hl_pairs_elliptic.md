# Sweep #7893 — Pairing Powers of Pythagorean Pairs II (hl-pairs) (`arXiv:2611.34902`, Cycle #551)

- **Date:** 2026-12-05
- **Paper:** *Pairing Powers of Pythagorean Pairs II*, `arXiv:2611.34902` (`Number Theory / Elliptic Curves / Diophantine Geometry`)
- **Contribution:** [#7625 — `contributions/2026-12-05_pythapotent_hl_pairs_elliptic/NOTE.md`](../contributions/2026-12-05_pythapotent_hl_pairs_elliptic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7923` | **Lemma ID:** `LEM-2026-12-05-333315911`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=489`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `7e356df8b3c3f174c3c757a66b6da3265c5dce01dc883b5bbf818800ecbb3e8b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems proving universal Cor 1 (h=1) & Cor 2 (h=3) Nat identities, Lemma 3 birational curve equation, Remark 1 crossed duality, parametric (m,n) triples, eq:dup check, and (5,4) 33-digit h=5 witness
Verified 489 pure-stdlib exact Fraction checks covering all Sec. 4 generators (5,3) h=1..5 and (5,4) h=1,3,4,5,7, Lemma 2 P2=(-6400, 787200) -> (8,15), and duplication eq:dup
Caught Nat sign-flip on (5,4) Cor 2 c^3 k = 2000 > d^3 l = 1920 and quartic left-associative subtraction underflow on (7,4) = 61^2 during Lean kernel verification
