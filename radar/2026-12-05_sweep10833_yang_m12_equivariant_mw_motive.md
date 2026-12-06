# Sweep #10833 — Decomposition of Z(Mbar_{1,2}) in DMtilde & Complete GW(k)-Presentation of CHtilde*(Mbar_{1,2}) (`arXiv:2605.11576`, Cycle #836)

- **Date:** 2026-12-05
- **Paper:** *The equivariant Milnor-Witt motive of Mbar_{1,2}*, `arXiv:2605.11576` (`Milnor-Witt Motives, Chow-Witt Rings & Moduli of Curves Mbar_{1,2}`)
- **Contribution:** [#10284 — `contributions/2026-12-05_yang_m12_equivariant_mw_motive/NOTE.md`](../contributions/2026-12-05_yang_m12_equivariant_mw_motive/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10863` | **Lemma ID:** `LEM-2026-12-05-333316195`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_yang_m12_equivariant_mw_motive.py`, `-W error`, 43 exact graded-ideal/GW-rank/mod24-torsion checks, sha256 `b43e9f79cd5efc46ce0fedb1906c5b26d6796f98cc5de517ec26d9ee8e239370`) + Lean 4.36.0 (`YangM12EquivariantMwMotive.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b43e9f79cd5efc46ce0fedb1906c5b26d6796f98cc5de517ec26d9ee8e239370`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Geometric MW-motive splitting (Theorem 12): avoids tangled eta mapping cones by proving Z(Mbar_{1,2}) ~= Z(Mbar_{1,1}) (+) Th(O(-1)) via the infinity section.
- Explicit Chow-Witt ring (Theorem ringex): presents CHtilde*(Mbar_{1,2}) over GW(k) with 5 graded generators and 17 explicit relations including 24*T^2 = 0 and V^2 = 0.
- Quadratic & real-locus enrichment: lifts ordinary integral Chow rings of genus-1 moduli stacks to full quadratic intersection theory over real fields.
