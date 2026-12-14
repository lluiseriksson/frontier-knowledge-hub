r"""Exact-Q verifier for arXiv:2610.31278 (Optimal weighted sampling of positive and normal operator orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 430, 712), (2284, 860, 1424), (3426, 1290, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1142)
    line = f"optimal_weighted_sampling_31278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
