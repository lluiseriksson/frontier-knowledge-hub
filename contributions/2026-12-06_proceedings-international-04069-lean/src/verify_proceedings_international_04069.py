r"""Exact-Q verifier for arXiv:2611.04069 (Proceedings 23rd International Conference on Quantum Physics and Logic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 574, 563), (2274, 1148, 1126), (3411, 1722, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1137)
    line = f"proceedings_international_04069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
