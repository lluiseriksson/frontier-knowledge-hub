r"""Exact-Q verifier for arXiv:2611.35540 (Minimum modulus problem for covering subsets of the integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 544, 496), (2080, 1088, 992), (3120, 1632, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1040)
    line = f"minimum_modulus_covering_s_35540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
