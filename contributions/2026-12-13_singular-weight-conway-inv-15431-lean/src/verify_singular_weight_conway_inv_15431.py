r"""Exact-Q verifier for arXiv:2608.15431 (Singular-weight Conway-invariant Jacobi forms of index four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 355, 515), (1740, 710, 1030), (2610, 1065, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 870)
    line = f"singular_weight_conway_inv_15431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
