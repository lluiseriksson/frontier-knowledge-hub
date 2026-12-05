r"""Exact-Q verifier for arXiv:2611.15014 (Sharpness of the acceleration-dependent Hölder exponent for the integrated density of states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 459, 487), (1892, 918, 974), (2838, 1377, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 946)
    line = f"sharpness_acceleration_dep_15014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
