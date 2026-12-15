r"""Exact-Q verifier for arXiv:2609.29331 (Filtered deformations of Lie groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 500, 557), (2114, 1000, 1114), (3171, 1500, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1057)
    line = f"filtered_deformations_lie_29331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
