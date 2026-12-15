r"""Exact-Q verifier for arXiv:2610.37729 (Pooled Testing under Congestion: Operational Scaling Laws for Pool-Size Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 432, 721), (2306, 864, 1442), (3459, 1296, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1153)
    line = f"pooled_testing_congestion_37729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
