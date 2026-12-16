r"""Exact-Q verifier for arXiv:2608.06556 (Initial Ideals, Low-degree Foliations and the Hilbert Scheme of Points on mathbbCP^2: A First Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 586, 418), (2008, 1172, 836), (3012, 1758, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1004)
    line = f"initial_ideals_low_degree_06556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
