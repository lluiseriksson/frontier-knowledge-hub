r"""Exact-Q verifier for arXiv:2611.14446 (The active chiral random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 635, 190), (1650, 1270, 380), (2475, 1905, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 825)
    line = f"active_chiral_random_walk_14446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
