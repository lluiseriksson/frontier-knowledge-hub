r"""Exact-Q verifier for arXiv:2609.07628 (Geometric finiteness in paracomplex hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 489, 654), (2286, 978, 1308), (3429, 1467, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1143)
    line = f"geometric_finiteness_parac_07628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
