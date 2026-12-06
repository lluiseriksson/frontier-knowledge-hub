# Sweep #10919 — Gorenstein Flat Preenvelopes Over Coherent/Ding-Chen Rings & Weakly Ding Injective Covers (`arXiv:2601.15469`, Cycle #922)

- **Date:** 2026-12-06
- **Paper:** *Gorenstein flat preenvelopes and weakly Ding injective covers*, `arXiv:2601.15469` (`Gorenstein Homological Algebra, Cotorsion Pairs & Ding-Chen Rings`)
- **Contribution:** [#10370 — `contributions/2026-12-06_iacob_gorenstein_flat_weak_ding/NOTE.md`](../contributions/2026-12-06_iacob_gorenstein_flat_weak_ding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10949` | **Lemma ID:** `LEM-2026-12-06-333316281`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_iacob_gorenstein_flat_weak_ding.py`, `-W error`, 150 exact self-injective Z/p^k Pontryagin character dual and Ext^1 cotorsion symmetry checks, sha256 `b960e66cd87fa9328acffc6558f08c5c408115027085664a7121d067439d08f8`) + Lean 4.36.0 (`IacobGorensteinFlatWeakDing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b960e66cd87fa9328acffc6558f08c5c408115027085664a7121d067439d08f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Gorenstein flat preenvelopes (Theorem 5, Prop. 13): establishes direct-product closure and preenvelopingness of GF over left coherent rings with character-dual Ding injectives, including all Ding-Chen rings.
- Weakly Ding injective decomposition & 5-way equivalence (Prop. 1, Theorems 3, 6): decomposes wDI into FP-injective plus Ding injective and proves Enochs-type covering equivalences.
