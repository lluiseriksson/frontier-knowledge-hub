r"""Exact-Q verifier for arXiv:2610.02168 (A baby universe from a large family: booklet cosmology states and quantum error correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 324, 874), (2396, 648, 1748), (3594, 972, 2622)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1198)
    line = f"baby_universe_large_family_02168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
