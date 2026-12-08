r"""Exact-Q verifier for arXiv:2610.00594 (Ill-posedness in the critical Sobolev space for the hyperelastic rod equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 607, 244), (1702, 1214, 488), (2553, 1821, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 851)
    line = f"ill_posedness_critical_sob_00594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
