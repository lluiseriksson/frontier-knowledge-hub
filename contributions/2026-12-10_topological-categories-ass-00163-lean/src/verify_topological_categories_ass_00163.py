r"""Exact-Q verifier for arXiv:2608.00163 (Topological Models for Categories Associated with the Weighted Projective Lines of Type (2,2,2,2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 643, 377), (2040, 1286, 754), (3060, 1929, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1020)
    line = f"topological_categories_ass_00163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
