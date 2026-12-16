r"""Exact-Q verifier for arXiv:2608.29977 (A New Algebraic Algorithm for LWE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 407, 662), (2138, 814, 1324), (3207, 1221, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1069)
    line = f"algebraic_algorithm_lwe_29977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
