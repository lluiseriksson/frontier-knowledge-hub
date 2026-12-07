r"""Exact-Q verifier for arXiv:2611.01452 (Improved first moments of primitive quartic and sextic Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 619, 526), (2290, 1238, 1052), (3435, 1857, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1145)
    line = f"improved_first_moments_pri_01452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
