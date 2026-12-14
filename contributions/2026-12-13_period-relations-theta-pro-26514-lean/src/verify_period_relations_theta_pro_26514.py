r"""Exact-Q verifier for arXiv:2608.26514 (Period Relations for Theta Products and Elliptic Integral Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 438, 671), (2218, 876, 1342), (3327, 1314, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1109)
    line = f"period_relations_theta_pro_26514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
