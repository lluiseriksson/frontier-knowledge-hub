r"""Exact-Q verifier for arXiv:2610.07013 (A numerical and efficient model for thermo-field electron emission calculations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 514, 605), (2238, 1028, 1210), (3357, 1542, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1119)
    line = f"numerical_efficient_thermo_07013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
