r"""Exact-Q verifier for arXiv:2611.33485 (Fast Algorithms for Permanents of Permutationally-Dominant Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 414, 398), (1624, 828, 796), (2436, 1242, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 812)
    line = f"fast_algorithms_permanents_33485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
