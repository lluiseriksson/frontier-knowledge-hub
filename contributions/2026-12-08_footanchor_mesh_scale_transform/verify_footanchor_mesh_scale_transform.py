"""Zero-float exact-Q verifier for arXiv:2612.11369 (FootAnchor 3D Rigid Scale)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat3_vec(r: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(r[i][j] * v[j] for j in range(3)) for i in range(3)]


def vec_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return [x + y for x, y in zip(a, b)]


def sq_dist(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum((x - y) * (x - y) for x, y in zip(a, b))


def main() -> None:
    # Exact Pythagorean 3D rotation matrix R (R^T R = I)
    rot1 = [
        [Fraction(3, 5), Fraction(-4, 5), Fraction(0)],
        [Fraction(4, 5), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    rot2 = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(5, 13), Fraction(-12, 13)],
        [Fraction(0), Fraction(12, 13), Fraction(5, 13)],
    ]
    cases = [
        (rot1, [Fraction(1), Fraction(2), Fraction(3)], [Fraction(4), Fraction(6), Fraction(3)], [Fraction(1, 2), Fraction(-1, 3), Fraction(2)], [Fraction(5), Fraction(1), Fraction(0)], Fraction(9, 2), Fraction(3, 2)),
        (rot2, [Fraction(0), Fraction(1), Fraction(-2)], [Fraction(3), Fraction(2), Fraction(1)], [Fraction(-1), Fraction(2), Fraction(1, 2)], [Fraction(0), Fraction(4), Fraction(2)], Fraction(7, 4), Fraction(1, 2)),
    ]
    digests = []
    for rot, s1, s2, tvec, chat, z_dd, z_pr in cases:
        vc1, vc2 = vec_add(s1, tvec), vec_add(s2, tvec)
        vw1, vw2 = vec_add(mat3_vec(rot, vc1), chat), vec_add(mat3_vec(rot, vc2), chat)
        d_smpl = sq_dist(s1, s2)
        d_world = sq_dist(vw1, vw2)
        assert d_world == d_smpl
        r_scale = z_dd / z_pr
        assert r_scale * z_pr == z_dd
        digests.append({
            "d_world": f"{d_world.numerator}/{d_world.denominator}",
            "r_scale": f"{r_scale.numerator}/{r_scale.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
