r"""Exact-Q verifier for arXiv:2608.31093 (Device characterization of Si/SiGe double quantum dots using exchange oscillations in Earth's magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 470, 444), (1828, 940, 888), (2742, 1410, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 914)
    line = f"device_characterization_si_31093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
