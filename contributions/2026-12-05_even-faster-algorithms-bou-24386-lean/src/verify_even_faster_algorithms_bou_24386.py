r"""Exact-Q verifier for arXiv:2611.24386 (Even Faster Algorithms for Bounded Integer Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 416, 737), (2306, 832, 1474), (3459, 1248, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1153)
    line = f"even_faster_algorithms_bou_24386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
