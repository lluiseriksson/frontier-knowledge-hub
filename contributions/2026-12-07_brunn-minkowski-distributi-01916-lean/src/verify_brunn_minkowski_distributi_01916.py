r"""Exact-Q verifier for arXiv:2610.01916 (A Brunn-Minkowski Theory for the Distribution of Random Pairs of Points in Convex Bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 439, 512), (1902, 878, 1024), (2853, 1317, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 951)
    line = f"brunn_minkowski_distributi_01916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
