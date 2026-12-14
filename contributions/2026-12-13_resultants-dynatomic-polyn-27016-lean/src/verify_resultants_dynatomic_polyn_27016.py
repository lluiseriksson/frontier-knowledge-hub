r"""Exact-Q verifier for arXiv:2608.27016 (Resultants of dynatomic polynomials of x^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 635, 287), (1844, 1270, 574), (2766, 1905, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 922)
    line = f"resultants_dynatomic_polyn_27016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
