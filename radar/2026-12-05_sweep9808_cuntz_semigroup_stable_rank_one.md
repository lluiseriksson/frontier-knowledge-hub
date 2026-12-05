# Sweep #9808 — Cuntz Semigroup & Order-Cancellation of Stable Rank One Rings (`arXiv:2609.15670`, Cycle #701)

- **Date:** 2026-12-05
- **Paper:** *The Cuntz semigroup of rings with stable rank one*, `arXiv:2609.15670` (`Associative Rings & Algebraic K-Theory / Cuntz Semigroups`)
- **Contribution:** [#9424 — `contributions/2026-12-05_cuntz_semigroup_stable_rank_one/NOTE.md`](../contributions/2026-12-05_cuntz_semigroup_stable_rank_one/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9838` | **Lemma ID:** `LEM-2026-12-05-333316060`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_cuntz_semigroup_stable_rank_one.py`, `-W error`, 882 exact projection/cancellation/complement/sr1-unit checks, sha256 `cce6297682b3ad55143c17a60e1b2baeaaef5217c5902cd278b56d51b71a18fd`) + Lean 4.36.0 (`CuntzSemigroupStableRankOne.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `cce6297682b3ad55143c17a60e1b2baeaaef5217c5902cd278b56d51b71a18fd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Pure-submodule & monoid isomorphism (`Theorem A`, `Corollary A`): proves for arbitrary rings `R` with stable rank `1` that `P <~ Q` iff `P` embeds as a pure submodule of `Q`, `P ~ Q` iff `P ~= Q`, and `V^*(R) -> CP(R)` is a monoid isomorphism.
Order-cancellation with finite or complemented summands (`Theorems B & C`): extends Evans cancellation (`P (+) T <~ Q (+) T => P <~ Q`) from finitely generated `T` to complemented pairs `D <= C <= R^n` (`D (+) E <~ R^n <~ C (+) E`).
Projector & semilocal unit verification: `verify_cuntz_semigroup_stable_rank_one.py` validates `882` exact checks across section-retraction projectors, complement inequalities, and `Z/p^k Z` stable rank one lifts.
