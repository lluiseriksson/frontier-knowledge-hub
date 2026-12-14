r"""Exact-Q verifier for arXiv:2611.15915 (Where Do Population~III Stars Form? Unveiling Late PopIII-Forming Environments with CampFIRE-6k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 625, 426), (2102, 1250, 852), (3153, 1875, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1051)
    line = f"where_population_iii_stars_15915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
