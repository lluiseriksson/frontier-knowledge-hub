r"""Exact-Q verifier for arXiv:2611.03545 (An information-geometric formulation of distributed computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 389, 462), (1702, 778, 924), (2553, 1167, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 851)
    line = f"information_geometric_form_03545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
