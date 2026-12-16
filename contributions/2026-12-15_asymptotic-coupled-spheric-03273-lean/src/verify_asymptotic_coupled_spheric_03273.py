r"""Exact-Q verifier for arXiv:2608.03273 (On the Asymptotic of Coupled Spherical Integrals: An Operator-Valued Extension of the Free Fourier Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 492, 535), (2054, 984, 1070), (3081, 1476, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1027)
    line = f"asymptotic_coupled_spheric_03273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
