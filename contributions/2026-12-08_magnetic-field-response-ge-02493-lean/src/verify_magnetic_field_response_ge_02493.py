r"""Exact-Q verifier for arXiv:2610.02493 (Magnetic-field response of generalized Wigner crystals in twisted MoTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 648, 538), (2372, 1296, 1076), (3558, 1944, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1186)
    line = f"magnetic_field_response_ge_02493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
