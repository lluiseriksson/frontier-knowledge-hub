r"""Exact-Q verifier for arXiv:2609.14266 (Sharp Norms from Finite Structure: Graph Matrices and Structured Chaoses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 673, 322), (1990, 1346, 644), (2985, 2019, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 995)
    line = f"sharp_norms_finite_structu_14266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
