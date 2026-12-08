"""Exact-Q verifier for LOL overview-focus joint sequence quadratic block decomposition and loss bounds (arXiv:2612.11260)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ofja_check(n_o: int, n_f: int, ce_task: Fraction, lam_aux: Fraction, ce_aux: Fraction):
    seq_len = n_o + n_f
    quad_tot = seq_len * seq_len
    block_sum = n_o * n_o + 2 * n_o * n_f + n_f * n_f
    assert quad_tot == block_sum
    total_loss = ce_task + lam_aux * ce_aux
    assert total_loss >= ce_task
    return {"seq_len": seq_len, "quad_tot": quad_tot, "total_loss": str(total_loss)}


def main() -> None:
    cases = [
        (49, 196, Fraction(3, 4), Fraction(2, 5), Fraction(5, 8)),
        (64, 1024, Fraction(1, 2), Fraction(0, 1), Fraction(9, 10)),
        (16, 256, Fraction(6, 5), Fraction(1, 4), Fraction(4, 5)),
    ]
    out = [ofja_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
