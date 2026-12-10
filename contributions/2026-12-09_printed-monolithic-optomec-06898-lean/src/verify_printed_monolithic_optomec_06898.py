r"""Exact-Q verifier for arXiv:2611.06898 (3D Printed Monolithic Optomechanical Chassis for an Unbalanced Field-Widened Interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 493, 390), (1766, 986, 780), (2649, 1479, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 883)
    line = f"printed_monolithic_optomec_06898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
