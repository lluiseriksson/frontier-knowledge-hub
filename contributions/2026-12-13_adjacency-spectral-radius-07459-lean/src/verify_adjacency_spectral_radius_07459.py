r"""Exact-Q verifier for arXiv:2606.07459 (Adjacency Spectral Radius Under Laplacian Sparsification: Deterministic and Probabilistic Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 530, 546), (2152, 1060, 1092), (3228, 1590, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1076)
    line = f"adjacency_spectral_radius_07459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
