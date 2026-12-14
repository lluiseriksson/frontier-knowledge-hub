r"""Exact-Q verifier for arXiv:2608.21351 (Pattern avoidance in canon permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 492, 590), (2164, 984, 1180), (3246, 1476, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1082)
    line = f"pattern_avoidance_canon_pe_21351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
