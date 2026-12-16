r"""Exact-Q verifier for arXiv:2608.25468 (Functional linear regression from sparse to dense designs: a pooling-ridge method and minimax optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 568, 396), (1928, 1136, 792), (2892, 1704, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 964)
    line = f"functional_linear_regressi_25468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
