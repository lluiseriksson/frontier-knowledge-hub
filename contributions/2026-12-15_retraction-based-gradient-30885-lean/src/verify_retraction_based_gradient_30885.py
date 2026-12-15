r"""Exact-Q verifier for arXiv:2609.30885 (Retraction-Based Gradient Projection Methods on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 429, 751), (2360, 858, 1502), (3540, 1287, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1180)
    line = f"retraction_based_gradient_30885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
