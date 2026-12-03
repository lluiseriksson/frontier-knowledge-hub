# Sweep #496 — Raccoon Diagrams for Knots and Links: Constructive All-Length Proof of Lemma num nonalt (Over/Under Face Balance), Zero-Axiom Lemma no 3 & 8,190-Cycle Audit in Lean 4 (`arXiv:2612.02181`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Henry Riley & Scott Taylor ([arXiv:2612.02181](https://arxiv.org/abs/2612.02181))
- **Contribution:** `contributions/2026-12-02_raccoon-diagrams-face-balance-and-crossing-patch-center-lean` (#479)
- **Verification:** Python `0/0/0` (`7fff7308919442a8`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive All-Length Proof of `Lemma num nonalt` & Zero-Axiom `Lemma no 3` (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `overCount sigma = underCount sigma` and even `nonaltCount` for EVERY closed face-boundary cycle of arbitrary length, plus proves over+under incidence forces `>= 3` nonalt faces with `[]` axioms.
  - **Exhaustive 8,190-Cycle (`k=1..12`) & 16-Crossing Audit (`0/0/0`):** confirms exact balance on all `8,190` closed face walks and verifies exact crossing face-count histogram `{0:1, 1:0, 2:4, 3:4, 4:7}`.
