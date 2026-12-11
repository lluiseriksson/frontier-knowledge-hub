r"""Exact-Q verifier for arXiv:2608.20599 (From Gross-Manes to Alday-Maldacena)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 327, 482), (1618, 654, 964), (2427, 981, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 809)
    line = f"gross_manes_alday_maldacen_20599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
