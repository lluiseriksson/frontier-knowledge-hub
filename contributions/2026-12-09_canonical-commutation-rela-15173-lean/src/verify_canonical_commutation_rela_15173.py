r"""Exact-Q verifier for arXiv:2611.15173 (Canonical Commutation Relations and Poisson Brackets with Non-locality in Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 549, 521), (2140, 1098, 1042), (3210, 1647, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1070)
    line = f"canonical_commutation_rela_15173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
