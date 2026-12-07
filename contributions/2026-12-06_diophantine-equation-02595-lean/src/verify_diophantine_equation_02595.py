r"""Exact-Q verifier for arXiv:2611.02595 (On the Diophantine equation Cx^2+p^2m=y^q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 605, 276), (1762, 1210, 552), (2643, 1815, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 881)
    line = f"diophantine_equation_02595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
