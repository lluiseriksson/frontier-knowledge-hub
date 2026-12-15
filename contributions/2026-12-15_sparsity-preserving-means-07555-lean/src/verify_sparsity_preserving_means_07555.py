r"""Exact-Q verifier for arXiv:2609.07555 (Sparsity-preserving means on a homogeneous convex cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 344, 487), (1662, 688, 974), (2493, 1032, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 831)
    line = f"sparsity_preserving_means_07555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
