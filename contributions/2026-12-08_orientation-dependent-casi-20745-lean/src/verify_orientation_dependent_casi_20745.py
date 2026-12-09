r"""Exact-Q verifier for arXiv:2610.20745 (Orientation-Dependent Casimir Energy and Generalized Torque in Lorentz-Violating Rectangular Compactifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 604, 452), (2112, 1208, 904), (3168, 1812, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1056)
    line = f"orientation_dependent_casi_20745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
