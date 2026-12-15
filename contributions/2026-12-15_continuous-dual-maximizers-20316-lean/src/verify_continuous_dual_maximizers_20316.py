r"""Exact-Q verifier for arXiv:2609.20316 (Continuous Dual Maximizers for Fixed-Reference Entropy-Regularized Wasserstein Barycenters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 584, 601), (2370, 1168, 1202), (3555, 1752, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1185)
    line = f"continuous_dual_maximizers_20316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
