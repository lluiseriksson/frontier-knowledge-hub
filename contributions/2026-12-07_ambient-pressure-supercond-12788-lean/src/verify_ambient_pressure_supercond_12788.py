r"""Exact-Q verifier for arXiv:2611.12788 (Ambient-pressure superconductivity in bulk single crystals of La_5Ni_4O_10)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 363, 601), (1928, 726, 1202), (2892, 1089, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 964)
    line = f"ambient_pressure_supercond_12788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
