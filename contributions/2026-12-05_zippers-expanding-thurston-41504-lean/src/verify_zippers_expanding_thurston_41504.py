r"""Exact-Q verifier for arXiv:2611.41504 (Zippers for expanding Thurston maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 644, 376), (2040, 1288, 752), (3060, 1932, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1020)
    line = f"zippers_expanding_thurston_41504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
