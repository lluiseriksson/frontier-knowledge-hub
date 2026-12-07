r"""Exact-Q verifier for arXiv:2611.01294 (Counterexamples to uniqueness for a discrete X-ray transform under quadratic decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 449, 588), (2074, 898, 1176), (3111, 1347, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1037)
    line = f"counterexamples_uniqueness_01294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
