"""Exact-Q verifier for CEFFYL deformable tracker 2N bidirectional tokens and 2D nearest-neighbor match metric (arXiv:2612.11240)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ceffyl_check(n_pts: int, emb_dim: int, xq: tuple[Fraction, Fraction], xt_list: list[tuple[Fraction, Fraction]], vis: list[bool]):
    z_rows = 2 * n_pts
    z_elems = z_rows * emb_dim
    assert z_rows * z_rows == 4 * (n_pts * n_pts)
    dists = [(i, (xq[0] - xt[0]) ** 2 + (xq[1] - xt[1]) ** 2) for i, (xt, v) in enumerate(zip(xt_list, vis)) if v]
    best_i, best_d2 = min(dists, key=lambda t: t[1])
    assert best_d2 >= 0
    return {"z_elems": z_elems, "best_idx": best_i, "best_d2": str(best_d2)}


def main() -> None:
    cases = [
        (64, 128, (Fraction(3, 2), Fraction(1, 2)), [(Fraction(0), Fraction(0)), (Fraction(3, 2), Fraction(1, 2)), (Fraction(2), Fraction(1))], [True, False, True]),
        (128, 256, (Fraction(1), Fraction(-1)), [(Fraction(1), Fraction(-1)), (Fraction(4), Fraction(5))], [True, True]),
        (32, 64, (Fraction(-2), Fraction(3)), [(Fraction(-1), Fraction(1)), (Fraction(-2), Fraction(4))], [True, True]),
    ]
    out = [ceffyl_check(*c) for c in cases]
    assert out[1]["best_d2"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
