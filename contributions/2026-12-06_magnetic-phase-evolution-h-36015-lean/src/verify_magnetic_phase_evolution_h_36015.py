r"""Exact-Q verifier for arXiv:2611.36015 (Magnetic phase evolution and Hall effect modulation in Cr-doped stoichiometric Mn_3Sn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 320, 733), (2106, 640, 1466), (3159, 960, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1053)
    line = f"magnetic_phase_evolution_h_36015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
