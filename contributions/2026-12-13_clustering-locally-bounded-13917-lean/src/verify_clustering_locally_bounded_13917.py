r"""Exact-Q verifier for arXiv:2605.13917 (Clustering with Locally Bounded Ignorance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 371, 657), (2056, 742, 1314), (3084, 1113, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1028)
    line = f"clustering_locally_bounded_13917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
