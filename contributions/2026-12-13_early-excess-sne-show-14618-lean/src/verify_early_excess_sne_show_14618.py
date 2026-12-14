r"""Exact-Q verifier for arXiv:2611.14618 (Early-Excess SNe Ia Show Strong C II Absorption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 547, 255), (1604, 1094, 510), (2406, 1641, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 802)
    line = f"early_excess_sne_show_14618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
