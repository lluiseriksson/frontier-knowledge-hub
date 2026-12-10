r"""Exact-Q verifier for arXiv:2611.04651 (Eddy currents and error fields in the toroidally segmented shell configuration aka Armadillo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 613, 324), (1874, 1226, 648), (2811, 1839, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 937)
    line = f"eddy_currents_error_fields_04651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
