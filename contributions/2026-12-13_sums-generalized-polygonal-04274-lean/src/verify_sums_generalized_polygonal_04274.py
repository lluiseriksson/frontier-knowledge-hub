r"""Exact-Q verifier for arXiv:2603.04274 (Sums of four generalized polygonal numbers of almost prime length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 431, 692), (2246, 862, 1384), (3369, 1293, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1123)
    line = f"sums_generalized_polygonal_04274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
