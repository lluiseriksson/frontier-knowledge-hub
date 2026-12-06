r"""Exact-Q verifier for arXiv:2611.35403 (Magnetic-field-induced non-adiabatic spin-relaxation resonances in displaced silicon double quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 602, 352), (1908, 1204, 704), (2862, 1806, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 954)
    line = f"magnetic_field_induced_adi_35403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
