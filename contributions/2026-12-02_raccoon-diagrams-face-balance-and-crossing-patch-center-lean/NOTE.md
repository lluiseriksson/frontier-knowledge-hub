# Raccoon Diagrams for Knots and Links: Constructive All-Length Proof of Lemma num nonalt (Over/Under Face Balance), Zero-Axiom Lemma no 3 & 8,190-Cycle Audit in Lean 4

- **Original Paper:** Henry Riley & Scott Taylor, [arXiv:2612.02181](https://arxiv.org/abs/2612.02181)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fff7308919442a8`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_raccoon_diagram_face_balance.py`](src/verify_raccoon_diagram_face_balance.py), [`lean/RaccoonDiagramFaceBalance.lean`](lean/RaccoonDiagramFaceBalance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henry Riley and Scott Taylor ([arXiv:2612.02181](https://arxiv.org/abs/2612.02181), *Raccoon diagrams for knots and links*) prove Lemma `num nonalt` (for every boundary component `sigma` of every face of a link diagram, the number of overedges equals the number of underedges) and Lemma `no 3` (at any crossing incident to both an overedge and an underedge in a squarely nonalternating `(R1)+(R2)` diagram, the crossing must be a patch center).

## Our Verified Contribution

1. **Constructive All-Length Telescoping Proof of `Lemma num nonalt` & Zero-Axiom `Lemma no 3` (Lean 4):** Proves `totalWeight es = 2*overCount es - 2*underCount es` and the exact walk-telescoping identity `totalWeight es = endSign lastEnd - endSign prevEnd` for EVERY crossing-alternating walk of arbitrary length; deduces `overCount sigma = underCount sigma`, evenness `nonaltCount sigma = 2*overCount sigma`, and the `>= 2` lower bound for nonalternating faces; plus proves with ZERO axioms (`[]`) that any crossing incident to both an overedge and an underedge touches `>= 3` nonalternating faces (forcing a patch center under `no 3`).
2. **Exhaustive 8,190-Cycle & 16-Crossing Neighborhood Audit (Python `0/0/0`):** Enumerates ALL `8,190 = sum_{k=1}^{12} 2^k` valid closed face-boundary cycles of lengths `k = 1..12` confirming `over == under` on every cycle, and audits all `16` crossing configurations confirming `{0:1, 1:0, 2:4, 3:4, 4:7}` (impossible to have exactly `1` nonalt face; `2` nonalt faces are ALWAYS adjacent).
