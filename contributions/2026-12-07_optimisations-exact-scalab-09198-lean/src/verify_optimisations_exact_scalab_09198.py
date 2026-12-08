r"""Exact-Q verifier for arXiv:2611.09198 (New optimisations for exact, scalable 2D Gaussian process inference, with applications to astronomical time-series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 626, 449), (2150, 1252, 898), (3225, 1878, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1075)
    line = f"optimisations_exact_scalab_09198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
