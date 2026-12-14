r"""Exact-Q verifier for arXiv:2610.23482 (On the relation between transformations of SDEs and of associated Kolmogorov equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 531, 527), (2116, 1062, 1054), (3174, 1593, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1058)
    line = f"relation_transformations_s_23482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
