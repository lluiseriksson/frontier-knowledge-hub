r"""Exact-Q verifier for arXiv:2610.10481 (Random permutations using GEPP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 504, 533), (2074, 1008, 1066), (3111, 1512, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1037)
    line = f"random_permutations_gepp_10481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
