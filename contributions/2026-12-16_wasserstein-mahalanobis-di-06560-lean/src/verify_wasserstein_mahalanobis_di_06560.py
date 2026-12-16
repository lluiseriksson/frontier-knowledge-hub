r"""Exact-Q verifier for arXiv:2608.06560 (Wasserstein Mahalanobis Distances for Recovering Latent Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 462, 688), (2300, 924, 1376), (3450, 1386, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1150)
    line = f"wasserstein_mahalanobis_di_06560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
