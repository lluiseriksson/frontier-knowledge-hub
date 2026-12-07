# Sweep #17206 — Tree-Child Network Recurrence (`arXiv:2612.06641`, Cycle #1424)

- **Date:** 2026-12-07
- **Paper:** *Full asymptotic enumeration of tree-child networks via an Airy semigroup*, `arXiv:2612.06641` (`math.CO`)
- **Contribution:** [#16094 — `contributions/2026-12-07_tree_child_network_recurrence/NOTE.md`](../contributions/2026-12-07_tree_child_network_recurrence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17236` | **Lemma ID:** `LEM-2026-12-07-333316783`
- **Verification:** **CLEAN PASS** — verify_tree_child_network_recurrence.py verified exact Fuchs-Yu-Zhang b_{r,s} table and d_N(m) rational recurrence bijection up to N = 14 (a_1..a_5 = [1, 7, 106, 2575, 87595]) (SHA-256 `65649cb8f5c900a767941a64305b51f2146fabc83fa5db3b138352ffd89ccee0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `bTableRow`, exact length invariant `b_row_length`, diagonal identity `b_{n, n} = (3n - 2) * a_{n-1}`, and numerator difference `cDown_diff_two` in zero-axiom Lean 4.36.0.
- Verified exact agreement between integer sums `eq:b-sum`, rational `eq:b-local`, and `d_N(m)` walk transitions up to `N = 14` (`lem:d-recurrence`).
- Verified exact maximally reticulated tree-child counts `TC_{n, n-1}` (`[1, 2, 42, 2544, 309000]`) with zero floats.
