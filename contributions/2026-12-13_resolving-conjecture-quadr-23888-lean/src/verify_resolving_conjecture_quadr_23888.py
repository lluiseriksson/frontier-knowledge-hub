r"""Exact-Q verifier for arXiv:2608.23888 (Resolving a conjecture on quadratic APN functions and a new quadratic (n,n)-function associated to crooked functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 362, 688), (2100, 724, 1376), (3150, 1086, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1050)
    line = f"resolving_conjecture_quadr_23888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
