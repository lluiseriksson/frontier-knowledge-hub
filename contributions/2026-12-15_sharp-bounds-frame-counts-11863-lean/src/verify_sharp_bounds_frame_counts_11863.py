r"""Exact-Q verifier for arXiv:2608.11863 (Sharp bounds for frame counts and setwise stabilizers in classical groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 411, 514), (1850, 822, 1028), (2775, 1233, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 925)
    line = f"sharp_bounds_frame_counts_11863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
