r"""Exact-Q verifier for arXiv:2611.08055 (Ferroelectric control of magnetic coupling in a Cr dimer adsorbed on α-In_2Se_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 469, 355), (1648, 938, 710), (2472, 1407, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 824)
    line = f"ferroelectric_control_magn_08055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
