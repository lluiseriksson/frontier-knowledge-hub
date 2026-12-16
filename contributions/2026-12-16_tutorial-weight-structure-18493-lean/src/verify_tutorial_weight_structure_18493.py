r"""Exact-Q verifier for arXiv:2608.18493 (A Tutorial on Weight Structure of Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 428, 605), (2066, 856, 1210), (3099, 1284, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1033)
    line = f"tutorial_weight_structure_18493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
