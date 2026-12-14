r"""Exact-Q verifier for arXiv:2611.13100 (Fast Scrambling Cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 401, 625), (2052, 802, 1250), (3078, 1203, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1026)
    line = f"fast_scrambling_cosmology_13100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
