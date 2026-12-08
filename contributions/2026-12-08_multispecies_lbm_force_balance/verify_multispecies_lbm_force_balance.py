"""Exact-Q verifier for multispecies LBM internal force balance sum F_{s,int} = 0 (arXiv:2612.11266)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def species_balance(masses: list[Fraction], vels: list[Fraction], couplings: list[list[Fraction]], ext_forces: list[Fraction]):
    n = len(masses)
    int_forces = []
    for i in range(n):
        fi = Fraction(0)
        for j in range(n):
            if i != j:
                fi += couplings[i][j] * (vels[j] - vels[i])
        int_forces.append(fi)
    assert sum(int_forces) == 0
    total_net = sum(fi + fe for fi, fe in zip(int_forces, ext_forces))
    assert total_net == sum(ext_forces)
    return {"int_sum": str(sum(int_forces)), "total_net": str(total_net), "ext_sum": str(sum(ext_forces))}


def main() -> None:
    cases = [
        (
            [Fraction(1), Fraction(4)],
            [Fraction(3, 2), Fraction(-1, 2)],
            [[Fraction(0), Fraction(5, 3)], [Fraction(5, 3), Fraction(0)]],
            [Fraction(2, 7), Fraction(-1, 7)],
        ),
        (
            [Fraction(1), Fraction(2), Fraction(5)],
            [Fraction(1, 3), Fraction(2, 3), Fraction(-1, 6)],
            [
                [Fraction(0), Fraction(1, 2), Fraction(3, 4)],
                [Fraction(1, 2), Fraction(0), Fraction(2, 5)],
                [Fraction(3, 4), Fraction(2, 5), Fraction(0)],
            ],
            [Fraction(1), Fraction(-1, 2), Fraction(1, 4)],
        ),
        (
            [Fraction(1), Fraction(1836)],
            [Fraction(10), Fraction(0)],
            [[Fraction(0), Fraction(7, 11)], [Fraction(7, 11), Fraction(0)]],
            [Fraction(0), Fraction(0)],
        ),
    ]
    out = [species_balance(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
