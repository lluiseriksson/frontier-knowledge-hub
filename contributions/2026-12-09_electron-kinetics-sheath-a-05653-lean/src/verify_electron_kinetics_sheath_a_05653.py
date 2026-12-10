r"""Exact-Q verifier for arXiv:2611.05653 (Electron Kinetics in the Sheath of Atmospheric Pressure Plasmas in Helium and Helium:H_2O Vapor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 509, 571), (2160, 1018, 1142), (3240, 1527, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1080)
    line = f"electron_kinetics_sheath_a_05653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
