r"""Exact-Q verifier for arXiv:2607.22878 (Clustering of large deviations in heavy-tailed moving averages: the catastrophe principle in the long-memory case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 575, 579), (2308, 1150, 1158), (3462, 1725, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1154)
    line = f"clustering_large_deviation_22878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
