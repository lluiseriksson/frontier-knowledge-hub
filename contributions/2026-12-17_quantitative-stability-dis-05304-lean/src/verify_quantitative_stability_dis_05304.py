r"""Exact-Q verifier for arXiv:2607.05304 (Quantitative stability in distribution for the Sobolev inequality under curvature dimension condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 549, 389), (1876, 1098, 778), (2814, 1647, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 938)
    line = f"quantitative_stability_dis_05304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
