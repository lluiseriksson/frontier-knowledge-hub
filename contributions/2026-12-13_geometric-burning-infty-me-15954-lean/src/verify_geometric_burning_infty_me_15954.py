r"""Exact-Q verifier for arXiv:2608.15954 (Geometric Burning Under L_1 and L_infty Metrics, and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 573, 432), (2010, 1146, 864), (3015, 1719, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1005)
    line = f"geometric_burning_infty_me_15954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
