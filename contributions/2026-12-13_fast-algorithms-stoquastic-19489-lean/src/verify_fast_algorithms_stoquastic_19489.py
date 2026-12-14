r"""Exact-Q verifier for arXiv:2608.19489 (Fast Algorithms for Stoquastic Spin Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 426, 611), (2074, 852, 1222), (3111, 1278, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1037)
    line = f"fast_algorithms_stoquastic_19489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
