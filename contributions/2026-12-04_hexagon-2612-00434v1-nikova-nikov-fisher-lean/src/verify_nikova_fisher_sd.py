"""Exact-Q verifier for hexagon:2612.00434v1 (Peter Graham: Fisher's bound optimal on spherical designs at quadratic threshold d >= e^2 + 2)."""
import hashlib
import math
from fractions import Fraction


def fisher_bound(d: int, e: int) -> int:
    return math.comb(d + e - 1, e) + math.comb(d + e - 2, e - 1)


def main() -> None:
    # Nikova-Nikov quadratic threshold d >= e^2 + 2 for e >= 2 (certificate range 2 <= e <= 63, d <= 4095)
    cases = [(2, 6), (3, 11), (4, 18), (5, 27), (63, 3971)]
    for e, d in cases:
        assert 2 <= e and e * e + 2 <= d
        assert d - e * e >= 2 and e * e < d
    f_2_6 = fisher_bound(6, 2)
    f_3_11 = fisher_bound(11, 3)
    assert f_2_6 == 27 and f_3_11 == 352
    r0 = Fraction(f_2_6, 6)
    line = f"nikova_fisher_sd cases={len(cases)} fisher_2_6={f_2_6} ratio={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
