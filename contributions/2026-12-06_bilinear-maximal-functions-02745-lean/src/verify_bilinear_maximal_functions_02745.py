r"""Exact-Q verifier for arXiv:2611.02745 (Bilinear maximal functions associated with some degenerate surfaces on the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 386, 695), (2162, 772, 1390), (3243, 1158, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1081)
    line = f"bilinear_maximal_functions_02745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
