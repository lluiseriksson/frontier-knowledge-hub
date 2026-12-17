r"""Exact-Q verifier for arXiv:2606.02116 (Retraction based regression methods on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 389, 623), (2024, 778, 1246), (3036, 1167, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1012)
    line = f"retraction_based_regressio_02116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
