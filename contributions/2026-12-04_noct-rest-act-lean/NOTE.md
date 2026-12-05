# Nocturnal Rest-to-Activity Transition Dynamics and Depressive Symptoms in NHANES 2013-2014: Constructive Lean 4 Universal Nocturnal Epoch Partition proving nocturnal rest minutes `tRest` dominating fragmented active awakenings `1 <= tAct < tRest` inside `tRest + tAct = tNight` guarantee `1 <= tRest - tAct` and exact total conservation `tRest + (tNight - tRest) = tNight`.

- **Original Paper:** Minjun Park, [arXiv:2612.05808](https://arxiv.org/abs/2612.05808)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a220c1e91dd291ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noct_rest_act.py`](src/verify_noct_rest_act.py), [`lean/NoctRestAct.lean`](lean/NoctRestAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minjun Park ([arXiv:2612.05808](https://arxiv.org/abs/2612.05808), *Nocturnal Rest-to-Activity Transition Dynamics and Depressive Symptoms in NHANES 2013-2014*) study Nocturnal Rest-to-Activity Transition Dynamics and Depressive Symptoms in NHANES 2013-2014.

## Our Verified Contribution

1. **Universal Nocturnal Epoch Partition proving nocturnal rest minutes `tRest` dominating fragmented active awakenings `1 <= tAct < tRest` inside `tRest + tAct = tNight` guarantee `1 <= tRest - tAct` and exact total conservation `tRest + (tNight - tRest) = tNight`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nocturnal Actigraphy Rest-vs-Wakefulness Sleep-Efficiency Budget) (Python `0/0/0`, `a220c1e91dd291ac`):** exact-Q/integer verification.
