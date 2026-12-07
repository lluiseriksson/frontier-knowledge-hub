# A Database of Binary Cyclic Codes for Constructions, and 666 Improved Binary Linear Codes (arXiv:2612.07889)

- **Author:** Scott Duplichan (`cs.IT`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_duplichan_binary_cyclic_database.py](verify_duplichan_binary_cyclic_database.py) — `133/133` exact cyclic-shift staircase and $\mathbb{F}_2[x]$ code checks pass (`CERT_SHA256=c16cb677352433830fc7acff95e1c2b636db7790b5cc1adfbd0b86ae7dbe71fc`).
  - Exhaustively verifies the Dvoretzky–Motzkin Cycle Lemma staircase theorem ($s_t \ge \lceil tn/w\rceil - 1$) across all binary words of lengths $n=4..10$ and weights $w=1..n-1$, together with exact sharpness attainment witnesses at every rung.
  - Verifies exact cyclic generator divisibility, minimum distance, and certified weight divisor on `[7,3,4]` (`poly=35`, `divisor=4`), binary Golay `[23,12,7]` (`poly=5343`) & even subcode `[23,11,8]` (`divisor=4`), BCH `[15,7,5]`, and `[15,5,7]`, alongside Table 1 counts ($1{,}305$ codes above Grassl bounds).
- **Lean 4.36.0 kernel:** [DuplichanBinaryCyclicDatabase.lean](lean/DuplichanBinaryCyclicDatabase.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
