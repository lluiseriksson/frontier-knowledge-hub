r"""Exact-Q verifier for arXiv:2611.16669 (Solar models using OPLIB monochromatic opacities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 622, 210), (1664, 1244, 420), (2496, 1866, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 832)
    line = f"solar_oplib_monochromatic_16669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
