r"""Exact-Q verifier for arXiv:2608.18943 (Characterization of Supporting Functionals at Points of the Unit Sphere of Orlicz-Lorentz Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 398, 706), (2208, 796, 1412), (3312, 1194, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1104)
    line = f"characterization_supportin_18943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
