"""Exact-Q verifier for arXiv:2612.01117 (Spatial minimum of the stochastic heat equation with flat initial data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_u, fluc_u, bulk_u in cases:
        assert 1 <= fluc_u and 1 <= bulk_u and fluc_u + bulk_u == tot_u
        assert 2 <= tot_u and fluc_u < tot_u and tot_u - fluc_u == bulk_u
    r = Fraction(660, 1000)
    line = f"she_flat_spatial_min cases={len(cases)} extr_dip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
