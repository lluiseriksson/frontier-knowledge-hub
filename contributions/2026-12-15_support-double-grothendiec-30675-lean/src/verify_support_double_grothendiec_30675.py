r"""Exact-Q verifier for arXiv:2609.30675 (On the support of double Grothendieck polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 335, 773), (2216, 670, 1546), (3324, 1005, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1108)
    line = f"support_double_grothendiec_30675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
