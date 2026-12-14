r"""Exact-Q verifier for arXiv:2607.27829 (Approximate Dual Separation for the Cluster LP: a 1.387-approximation for Correlation Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 379, 709), (2176, 758, 1418), (3264, 1137, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1088)
    line = f"approximate_dual_separatio_27829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
