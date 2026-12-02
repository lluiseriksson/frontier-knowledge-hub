# Sweep #439 — The Complexity of Discrete Colonel Blotto Games: Unconditional Exact Sharpening of lem:model:deficits & Constructive Lean 4 Proofs of lem:model:adjacent (`arXiv:2612.00487`)

- **Date (UTC):** 2026-12-02T21:09:28Z
- **Original author(s):** Martin Bichler & Abheek Ghosh ([arXiv:2612.00487](https://arxiv.org/abs/2612.00487))
- **Contribution:** `contributions/2026-12-02_discrete-colonel-blotto-sharpened-deficits-adjacent-inversion-and-share-lean` (#422)
- **Verification:** Python `0/0/0` (`bd76f6d53d1bf9bc`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Unconditional Exact Sharpening of `lem:model:deficits` (`4/4`, `0 Classical.choice`):** proves the exact identity `tv(d) + d_0 + d_H + 2 * sum min(d_j, d_{j-1}) = 2 * sum(d) <= 2g/beta` for all nonnegative deficits (strictly sharpening `2g/beta` whenever `d_0 + d_H + 2*adjMinSum > 0`) with exact equality characterization, plus cleared-denominator maximin duality-gap bound and complete even-`H` prefix-sum recovery & uniqueness (`lem:model:adjacent`).
  - **Executable Blotto & Support-Reduction Audit:** verifies `lem:model:adjacent` `L^1` stability + `5` sharp worst-case hits, `48` concrete `4x4` zero-sum game profiles, `eq:model:share` polynomial tie-breaking integrals vs. combinatorial summation (`n = 2, 3, 4`), and pure-`Q` RREF support reduction (`10 -> 7 <= mB = 9`, `lem:model:support`) (`0/0/0`).
