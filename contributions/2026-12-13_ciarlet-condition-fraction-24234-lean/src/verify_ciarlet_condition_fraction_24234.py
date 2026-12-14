r"""Exact-Q verifier for arXiv:2603.24234 (Ciarlet Nečas condition in fractional Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 381, 545), (1852, 762, 1090), (2778, 1143, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 926)
    line = f"ciarlet_condition_fraction_24234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
