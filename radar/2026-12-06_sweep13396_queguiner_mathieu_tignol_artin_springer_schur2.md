# Sweep #13396 — Queguiner-Mathieu-Tignol (arXiv:2504.16514): Artin-Springer Theorem in Schur Index 2 (`arXiv:2504.16514`, Cycle #1174)

- **Date:** 2026-12-06
- **Paper:** *A new proof of the Artin--Springer theorem in Schur index 2*, `arXiv:2504.16514` (`math.KT`)
- **Contribution:** [#12508 — `contributions/2026-12-06_queguiner_mathieu_tignol_artin_springer_schur2/NOTE.md`](../contributions/2026-12-06_queguiner_mathieu_tignol_artin_springer_schur2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13426` | **Lemma ID:** `LEM-2026-12-06-333316533`
- **Verification:** **CLEAN PASS** — verify_queguiner_mathieu_tignol_artin_springer_schur2.py PASS 1489/1489 + QueguinerTignolArtinSpringer.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `59ab5b663bb873abc29f60b1a173dec7599c527ee563eab30cfc06cdde12bd4a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified quaternion norm multiplicativity Nrd(xy)=Nrd(x)Nrd(y), x*conj(x)=Nrd(x), and positive anisotropy of generalized diagonal forms over (-1,-1), (-1,-3), and (-2,-5) over exact Fraction.
Checked characteristic-2 [1,1) quaternion associativity/norm across all 16 elements and degree-parity obstruction over F_2[t] + nilpotent zero divisors along Severi-Brauer conics.
Formalized 20 constructive Lean 4.36.0 theorems with zero axioms proving quaternion involution/norm laws, conic splitting zero divisors, char-2 degree parity, and Springer coprimality gcd(2, 2k+1)=1.
