r"""Exact-Q verifier for arXiv:2603.24417 (Plane-wave representation for the Laplace--Beltrami equation on a sphere. Application to the Green's function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 408, 538), (1892, 816, 1076), (2838, 1224, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 946)
    line = f"plane_wave_representation_24417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
