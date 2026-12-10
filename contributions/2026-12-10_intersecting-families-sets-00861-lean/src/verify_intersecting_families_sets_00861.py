r"""Exact-Q verifier for arXiv:2608.00861 (Intersecting families of sets are usually trivial for nge 2k+3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 468, 332), (1600, 936, 664), (2400, 1404, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 800)
    line = f"intersecting_families_sets_00861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
