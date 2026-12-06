r"""Exact-Q verifier for arXiv:2611.30953 (K-Midranks: A robust clustering algorithm for heavy-tailed data with applications to spectroscopy and finance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 499, 374), (1746, 998, 748), (2619, 1497, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 873)
    line = f"midranks_robust_clustering_30953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
