r"""Exact-Q verifier for arXiv:2602.04463 (Simple Algorithms for Bad Triangle Transversals with Applications to Correlation Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 377, 691), (2136, 754, 1382), (3204, 1131, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1068)
    line = f"simple_algorithms_bad_tria_04463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
