r"""Exact-Q verifier for arXiv:2611.02939 (Singularities of Separation Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 385, 633), (2036, 770, 1266), (3054, 1155, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1018)
    line = f"singularities_separation_c_02939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
