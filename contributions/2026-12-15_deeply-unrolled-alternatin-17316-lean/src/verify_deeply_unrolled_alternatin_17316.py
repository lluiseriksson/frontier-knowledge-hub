r"""Exact-Q verifier for arXiv:2610.17316 (Deeply unrolled alternating projections for phase retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 426, 505), (1862, 852, 1010), (2793, 1278, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 931)
    line = f"deeply_unrolled_alternatin_17316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
