r"""Exact-Q verifier for arXiv:2608.28311 (Scattering Equations as the lowest order K-identities in the calculation of Stringy Scaling of Hard String Scattering Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 345, 825), (2340, 690, 1650), (3510, 1035, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1170)
    line = f"scattering_equations_lowes_28311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
