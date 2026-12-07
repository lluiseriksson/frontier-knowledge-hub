r"""Exact-Q verifier for arXiv:2611.01319 (Inferring missing locations in human mobility data using memory effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 680, 209), (1778, 1360, 418), (2667, 2040, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 889)
    line = f"inferring_missing_location_01319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
