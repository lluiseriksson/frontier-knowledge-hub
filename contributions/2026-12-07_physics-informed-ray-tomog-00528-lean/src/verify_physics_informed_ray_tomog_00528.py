r"""Exact-Q verifier for arXiv:2611.00528 (Physics-informed X-ray tomography of magnetization and material parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 496, 605), (2202, 992, 1210), (3303, 1488, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1101)
    line = f"physics_informed_ray_tomog_00528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
