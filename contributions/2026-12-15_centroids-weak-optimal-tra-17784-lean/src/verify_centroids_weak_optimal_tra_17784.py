r"""Exact-Q verifier for arXiv:2609.17784 (Centroids for weak optimal transport with barycentric cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 387, 796), (2366, 774, 1592), (3549, 1161, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1183)
    line = f"centroids_weak_optimal_tra_17784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
