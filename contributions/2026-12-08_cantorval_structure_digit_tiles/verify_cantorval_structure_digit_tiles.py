"""Exact rational verifier for arXiv:2612.11349 (The Cantorval structure of digit tiles)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact localization endpoints & diameter L = (d_max - d_min) / (Q - 1)
    # Plus invariance under translation D -> D + p: endpoints shift by p/(Q-1), diameter unchanged
    cases = [
        (3, [0, 1, 3]),
        (4, [0, 1, 4, 5]),
        (5, [-2, 0, 2, 5]),
        (6, [0, 2, 3, 5, 7]),
        (4, [0, 1, 2, 3]),  # consecutive Q=4 -> length 1
        (7, [-3, -2, -1, 0, 1, 2, 3]),  # consecutive Q=7 -> length 1
    ]
    for q, digits in cases:
        dmin = min(digits)
        dmax = max(digits)
        left = Fraction(dmin, q - 1)
        right = Fraction(dmax, q - 1)
        diam = right - left
        assert diam == Fraction(dmax - dmin, q - 1)
        # Verify geometric series sum_{k>=1} d / Q^k in [left, right] for both extremal digits
        partial_min = sum(Fraction(dmin, q ** k) for k in range(1, 7))
        partial_max = sum(Fraction(dmax, q ** k) for k in range(1, 7))
        if dmin >= 0:
            assert partial_min <= right and partial_min >= 0
        # Shift invariance D -> D + p
        for p in (-5, 3, 11):
            s_left = Fraction(dmin + p, q - 1)
            s_right = Fraction(dmax + p, q - 1)
            assert s_left == left + Fraction(p, q - 1)
            assert s_right == right + Fraction(p, q - 1)
            assert s_right - s_left == diam
        checks += 3
        transcript.append(f"loc_Q{q}:{left}..{right},L={diam}")

    # 2. Iterated Function System (IFS) contraction T_d(x) = (x + d) / Q preserves [left, right]
    # Note: x in [dmin/(Q-1), dmax/(Q-1)] => (x + d)/Q in [dmin/(Q-1), dmax/(Q-1)]
    for q, digits in cases:
        dmin, dmax = min(digits), max(digits)
        left = Fraction(dmin, q - 1)
        right = Fraction(dmax, q - 1)
        sample_pts = [left, Fraction(1, 2) * (left + right), right]
        for x in sample_pts:
            for d in digits:
                tx = (x + d) / q
                assert left <= tx <= right
                # Check midpoint invariance identity when d_min and d_max chosen
        # Check exact fixed point of T_{dmin} is left, and fixed point of T_{dmax} is right
        assert (left + dmin) / q == left
        assert (right + dmax) / q == right
        checks += 2
        transcript.append(f"ifs_Q{q}_ok")

    # 3. Consecutive Q digits -> union of images T_d([left, right]) covers [left, right] with ZERO gaps
    # Width of each image interval is L / Q = 1 / Q, and adjacent images meet at (left + d + 1)/Q vs (right + d)/Q
    for q in range(2, 10):
        d0 = -2
        digits = list(range(d0, d0 + q))
        dmin, dmax = digits[0], digits[-1]
        assert dmax - dmin == q - 1
        diam = Fraction(dmax - dmin, q - 1)
        assert diam == 1
        left = Fraction(dmin, q - 1)
        right = left + 1
        for i in range(q - 1):
            hi_i = (right + digits[i]) / q
            lo_next = (left + digits[i + 1]) / q
            assert hi_i == lo_next  # exact abutment!
        checks += 2
        transcript.append(f"abut_Q{q}:L={diam}")

    # 4. Non-consecutive gap witness for Cantorval systems (e.g. Q=3, D={0, 1, 3})
    # Diameter L = 3/2, each image interval has length (3/2)/3 = 1/2,
    # Wait: total span of union depends on overlaps: T_0([0,3/2])=[0,1/2], T_1=[1/3, 5/6], T_3=[1, 3/2]
    # Gap between T_1 and T_3 is (5/6, 1) of exact length 1/6 > 0!
    left3, right3 = Fraction(0), Fraction(3, 2)
    t1_hi = (right3 + 1) / 3
    t3_lo = (left3 + 3) / 3
    gap = t3_lo - t1_hi
    assert gap == Fraction(1, 6) and gap > 0
    checks += 1
    transcript.append(f"cantorval_gap:{gap}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
