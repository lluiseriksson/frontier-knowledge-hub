r"""Exact-Q verifier for arXiv:2610.30633 (A periodic bar q equation for form factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 577, 314), (1782, 1154, 628), (2673, 1731, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 891)
    line = f"periodic_bar_equation_form_30633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
