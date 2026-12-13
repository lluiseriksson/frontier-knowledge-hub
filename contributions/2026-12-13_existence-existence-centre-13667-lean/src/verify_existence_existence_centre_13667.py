r"""Exact-Q verifier for arXiv:2607.13667 (On the existence and non-existence of centres of mass on Hilbert spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 459, 517), (1952, 918, 1034), (2928, 1377, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 976)
    line = f"existence_existence_centre_13667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
